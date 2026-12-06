import json
import math
from pathlib import Path
import types

import torch
from torch import nn
import torch.nn.functional as F
from transformers.integrations.moe import _grouped_mm


# Top-n (layer, expert) pairs by routed-token count across all MoE layers.
def top_experts(counts_path, n):
    layers = json.loads(Path(counts_path).read_text())["layers"]
    ranked = sorted(((c, int(l), e) for l, v in layers.items() for e, c, _ in v), reverse=True)
    return sorted((l, e) for _, l, e in ranked[:n])


def _param_a(*shape):
    bound = 1 / math.sqrt(shape[-2])
    return nn.Parameter(torch.empty(*shape).uniform_(-bound, bound))


def _param_b(*shape):
    return nn.Parameter(torch.zeros(*shape))


# LoRA tensor of the tuned experts scattered to all experts of the layer.
def _expand(moe, p):
    if len(moe.lora_ids) == moe.experts.num_experts:
        return p
    return p.new_zeros(moe.experts.num_experts, *p.shape[1:]).index_copy(0, moe.lora_ids, p)


def _lora(moe, x, name, offs):
    a = _expand(moe, getattr(moe, f"{name}_A")).to(x.dtype)
    b = _expand(moe, getattr(moe, f"{name}_B")).to(x.dtype)
    return _grouped_mm(_grouped_mm(x, a, offs), b, offs) * moe.lora_scale


def _router_logits(moe, h):
    logits = F.linear(h.float(), moe.gate.weight.float())
    if hasattr(moe, "router_A"):
        logits = logits + (h.float() @ moe.router_A) @ moe.router_B * moe.lora_scale
    return logits


# Grouped expert MLP with LoRA added to gate_up and down; same layout as HF grouped_mm.
def _experts_forward(moe, x, idx, w):
    ex = moe.experts
    k = idx.size(-1)
    ids, perm = torch.sort(idx.reshape(-1))
    tok = perm // k
    xs = x[tok]
    offs = torch.cumsum(torch.bincount(ids, minlength=ex.num_experts), 0, dtype=torch.int32)
    g, u = (_grouped_mm(xs, ex.gate_up_proj.transpose(-2, -1), offs) + _lora(moe, xs, "gate_up", offs)).chunk(2, dim=-1)
    h = ex.act_fn(g) * u
    y = _grouped_mm(h, ex.down_proj.transpose(-2, -1), offs) + _lora(moe, h, "down", offs)
    y = y * w.reshape(-1)[perm, None]
    return torch.zeros(x.shape, dtype=y.dtype, device=x.device).index_add(0, tok, y).to(x.dtype)


# MoE forward with LoRA. While merged into the base weights the native forward runs.
def _moe_forward(self, hidden_states):
    if self.lora_merged:
        return type(self).forward(self, hidden_states)
    shape = hidden_states.shape
    idx, w = self.route_tokens_to_experts(_router_logits(self, hidden_states))
    if torch.is_grad_enabled():
        self.load += torch.bincount(idx[self.token_mask.reshape(-1)].reshape(-1), minlength=self.experts.num_experts)
    out = _experts_forward(self, hidden_states.view(-1, shape[-1]), idx, w)
    return out.view(*shape) + self.shared_experts(hidden_states)


# Freeze the base; add LoRA to the given (layer, expert) pairs and optionally to every router.
def attach_moe_lora(model, experts, r, alpha, router):
    for p in model.parameters():
        p.requires_grad_(False)
    by_layer = {}
    for layer, e in experts:
        by_layer.setdefault(layer, []).append(e)
    for layer, block in enumerate(model.model.layers):
        moe = block.mlp
        if not hasattr(moe, "experts"):
            continue
        ex = moe.experts
        ids = by_layer.get(layer, [])
        moe.lora_layer = layer
        moe.lora_scale = alpha / r
        moe.lora_merged = False
        moe.register_buffer("lora_ids", torch.tensor(ids, dtype=torch.long), persistent=False)
        moe.register_buffer("load", torch.zeros(ex.num_experts, dtype=torch.long), persistent=False)
        moe.gate_up_A = _param_a(len(ids), ex.hidden_dim, r)
        moe.gate_up_B = _param_b(len(ids), r, 2 * ex.intermediate_dim)
        moe.down_A = _param_a(len(ids), ex.intermediate_dim, r)
        moe.down_B = _param_b(len(ids), r, ex.hidden_dim)
        if router:
            moe.router_A = _param_a(ex.hidden_dim, r)
            moe.router_B = _param_b(r, ex.num_experts)
        moe.forward = types.MethodType(_moe_forward, moe)


def _moes(model):
    return [m for m in model.modules() if hasattr(m, "lora_ids")]


def set_token_mask(model, mask):
    for moe in _moes(model):
        moe.token_mask = mask


# Per-layer routing load since the last call: normalized entropy and max share x n_experts.
def routing_stats(model):
    stats = {}
    for moe in _moes(model):
        p = moe.load.float() / moe.load.sum()
        ent = -(p * p.clamp_min(1e-12).log()).sum() / math.log(len(p))
        stats[moe.lora_layer] = (ent.item(), p.max().item() * len(p))
        moe.load.zero_()
    return stats


# Add s*A@B into the fused expert and router weights for generation; base kept in pinned CPU memory.
@torch.no_grad()
def merge_lora(model):
    for moe in _moes(model):
        ex = moe.experts
        if not hasattr(moe, "base_cpu"):
            moe.base_cpu = [t.detach().cpu().pin_memory() for t in (ex.gate_up_proj, ex.down_proj, moe.gate.weight)]
        for w, name in ((ex.gate_up_proj, "gate_up"), (ex.down_proj, "down")):
            delta = _expand(moe, getattr(moe, f"{name}_A")) @ _expand(moe, getattr(moe, f"{name}_B"))
            w.copy_(w.float() + delta.transpose(-2, -1) * moe.lora_scale)
        if hasattr(moe, "router_A"):
            moe.gate.weight.copy_(moe.gate.weight.float() + (moe.router_A @ moe.router_B).T * moe.lora_scale)
        moe.lora_merged = True


@torch.no_grad()
def restore_base(model):
    for moe in _moes(model):
        for t, src in zip((moe.experts.gate_up_proj, moe.experts.down_proj, moe.gate.weight), moe.base_cpu):
            t.copy_(src, non_blocking=True)
        moe.lora_merged = False


def lora_state_dict(model):
    return {n: p.detach().cpu().contiguous() for n, p in model.named_parameters() if p.requires_grad}


def load_lora_state(model, state):
    model.load_state_dict(state, strict=False)
