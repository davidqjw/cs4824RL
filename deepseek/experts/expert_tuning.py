import json
from pathlib import Path
import types

import torch
from torch import nn
import torch.nn.functional as F


# Full-parameter copy of one routed expert in fp32. weight() returns the bf16
# matrices used by training, generation and merge, so all three agree exactly.
class FullExpert(nn.Module):

    def __init__(self, gate_up, down):
        super().__init__()
        self.gate_up = nn.Parameter(gate_up.float().clone())
        self.down = nn.Parameter(down.float().clone())

    def weight(self):
        return self.gate_up.to(torch.bfloat16), self.down.to(torch.bfloat16)


# A LoRA variant only needs the same constructor and weight() interface.
EXPERT_KINDS = {"full": FullExpert}


# Top-n (layer, expert) pairs by routed-token count across all MoE layers.
def top_experts(counts_path, n):
    layers = json.loads(Path(counts_path).read_text())["layers"]
    ranked = sorted(((c, int(l), e) for l, v in layers.items() for e, c, _ in v), reverse=True)
    return sorted((l, e) for _, l, e in ranked[:n])


# MoE forward with tuned experts. With grad off (generation, scoring) the native
# forward runs on fused weights that sync_fused keeps equal to the tuned copies.
def _moe_forward(self, hidden_states):
    if not torch.is_grad_enabled():
        return type(self).forward(self, hidden_states)
    residuals, shape = hidden_states, hidden_states.shape
    logits = F.linear(hidden_states.float(), self.gate.weight.float())
    idx, w = self.route_tokens_to_experts(logits)
    x = hidden_states.view(-1, shape[-1])
    parts = []
    for e, expert in zip(self.tuned_ids, self.tuned):
        hit = idx == e
        tok = hit.any(-1).nonzero().squeeze(-1)
        parts.append((tok, (w * hit).sum(-1)[tok], expert))
        w = w.masked_fill(hit, 0)
    out = self.experts(x, idx, w)
    for tok, weight, expert in parts:
        gate_up, down = expert.weight()
        g, u = F.linear(x[tok], gate_up).chunk(2, dim=-1)
        y = F.linear(self.experts.act_fn(g) * u, down)
        out = out.index_add(0, tok, (y * weight[:, None]).to(out.dtype))
    return out.view(*shape) + self.shared_experts(residuals)


# Freeze the base and attach trainable copies of the given experts.
def attach_experts(model, experts, kind="full"):
    for p in model.parameters():
        p.requires_grad_(False)
    by_layer = {}
    for layer, e in experts:
        by_layer.setdefault(layer, []).append(e)
    for layer, ids in by_layer.items():
        moe = model.model.layers[layer].mlp
        moe.tuned_layer = layer
        moe.tuned_ids = ids
        moe.tuned = nn.ModuleList(
            EXPERT_KINDS[kind](moe.experts.gate_up_proj[e], moe.experts.down_proj[e]) for e in ids)
        moe.forward = types.MethodType(_moe_forward, moe)


def _tuned(model):
    for moe in model.modules():
        if hasattr(moe, "tuned"):
            for e, expert in zip(moe.tuned_ids, moe.tuned):
                yield moe, e, expert


# Copy the current tuned weights into the fused tensors before generation.
@torch.no_grad()
def sync_fused(model):
    for moe, e, expert in _tuned(model):
        gate_up, down = expert.weight()
        moe.experts.gate_up_proj[e].copy_(gate_up)
        moe.experts.down_proj[e].copy_(down)


# Trainable tensors keyed "<layer>.<expert>.<name>".
def tuned_state_dict(model):
    return {f"{moe.tuned_layer}.{e}.{name}": t.detach().cpu().contiguous()
            for moe, e, expert in _tuned(model) for name, t in expert.state_dict().items()}


def load_tuned_state(model, state):
    for moe, e, expert in _tuned(model):
        prefix = f"{moe.tuned_layer}.{e}."
        expert.load_state_dict({k[len(prefix):]: v for k, v in state.items() if k.startswith(prefix)})
