import argparse
import json
from pathlib import Path
import shutil
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experts"))

import torch
from huggingface_hub import snapshot_download
from safetensors import safe_open
from safetensors.torch import load_file, save_file

from expert_tuning import EXPERT_KINDS


def _read(base, weight_map, key):
    with safe_open(str(base / weight_map[key]), "pt") as f:
        return f.get_tensor(key)


# Write tuned experts into a copy of the base checkpoint, using the same
# weight() as training so the merged model equals the trained one.
def main():
    p = argparse.ArgumentParser()
    p.add_argument("--ckpt", required=True)
    p.add_argument("--out_dir", required=True)
    args = p.parse_args()
    ckpt, out = Path(args.ckpt), Path(args.out_dir)
    meta = json.loads((ckpt / "experts.json").read_text())
    state = load_file(str(ckpt / "experts.safetensors"))
    base = Path(snapshot_download(meta["model"]))
    weight_map = json.loads((base / "model.safetensors.index.json").read_text())["weight_map"]

    new = {}
    for layer, e in meta["experts"]:
        key = f"model.layers.{layer}.mlp.experts.{e}.{{}}_proj.weight"
        gate_up = torch.cat([_read(base, weight_map, key.format(n)) for n in ("gate", "up")])
        expert = EXPERT_KINDS[meta["kind"]](gate_up, _read(base, weight_map, key.format("down")))
        prefix = f"{layer}.{e}."
        expert.load_state_dict({k[len(prefix):]: v for k, v in state.items() if k.startswith(prefix)})
        with torch.no_grad():
            gate_up, down = expert.weight()
        gate, up = gate_up.chunk(2)
        new[key.format("gate")], new[key.format("up")], new[key.format("down")] = (
            gate.contiguous(), up.contiguous(), down.contiguous())

    changed = {weight_map[k] for k in new}
    out.mkdir(parents=True, exist_ok=True)
    for f in base.iterdir():
        if f.is_file() and f.name not in changed:
            shutil.copy(f, out / f.name)
    for shard in sorted(changed):
        tensors = load_file(str(base / shard))
        tensors.update({k: v for k, v in new.items() if weight_map[k] == shard})
        save_file(tensors, str(out / shard), metadata={"format": "pt"})
        print(f"rewrote {shard}", flush=True)
    print(f"merged {len(meta['experts'])} {meta['kind']} experts into {out}", flush=True)


if __name__ == "__main__":
    main()
