import argparse
import json
from pathlib import Path
import shutil

import torch
from huggingface_hub import snapshot_download
from safetensors.torch import load_file, save_file


# fp32 deltas s*A@B of one layer, keyed by base checkpoint names.
def _layer_delta(state, layer, ids, scale, router):
    p = f"model.layers.{layer}.mlp."
    gate_up = state[p + "gate_up_A"] @ state[p + "gate_up_B"] * scale
    down = state[p + "down_A"] @ state[p + "down_B"] * scale
    delta = {}
    for j, e in enumerate(ids):
        gate, up = gate_up[j].T.chunk(2)
        k = f"{p}experts.{e}."
        delta[k + "gate_proj.weight"], delta[k + "up_proj.weight"] = gate, up
        delta[k + "down_proj.weight"] = down[j].T
    if router:
        delta[p + "gate.weight"] = (state[p + "router_A"] @ state[p + "router_B"]).T * scale
    return delta


# Write W + s*A@B for the tuned experts (and routers) into a copy of the base checkpoint.
def main():
    p = argparse.ArgumentParser()
    p.add_argument("--ckpt", required=True)
    p.add_argument("--out_dir", required=True)
    args = p.parse_args()
    ckpt, out = Path(args.ckpt), Path(args.out_dir)
    meta = json.loads((ckpt / "moe_lora.json").read_text())
    state = load_file(str(ckpt / "moe_lora.safetensors"))
    scale = meta["alpha"] / meta["r"]
    by_layer = {int(k.split(".")[2]): [] for k in state}
    for layer, e in meta["experts"]:
        by_layer[layer].append(e)

    base = Path(snapshot_download(meta["model"]))
    weight_map = json.loads((base / "model.safetensors.index.json").read_text())["weight_map"]
    shards = sorted({f for k, f in weight_map.items()
                     if k.startswith("model.layers.") and int(k.split(".")[2]) in by_layer})
    out.mkdir(parents=True, exist_ok=True)
    for f in base.iterdir():
        if f.is_file() and f.name not in shards:
            shutil.copy(f, out / f.name)
    for shard in shards:
        tensors = load_file(str(base / shard))
        layers = {int(k.split(".")[2]) for k in tensors if k.startswith("model.layers.")} & by_layer.keys()
        n = 0
        for layer in sorted(layers):
            for k, d in _layer_delta(state, layer, by_layer[layer], scale, meta["router"]).items():
                if k in tensors:
                    tensors[k] = (tensors[k].float() + d).to(tensors[k].dtype).contiguous()
                    n += 1
        save_file(tensors, str(out / shard), metadata={"format": "pt"})
        print(f"rewrote {shard}: {n} tensors", flush=True)
    print(f"merged {len(meta['experts'])} LoRA experts, router={meta['router']} into {out}", flush=True)


if __name__ == "__main__":
    main()
