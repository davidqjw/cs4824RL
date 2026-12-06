"""RLOO training with a selectable LoRA scope; everything else is train/src/train_rloo_neo.py.

    python ablation/train_ablation.py --lora_targets attn <train_rloo_neo.py arguments>

--lora_targets is the only argument handled here. The rest is passed through
unchanged, so the reward (--s_max_cap) and the data (--problem_ids) are selected
with train_rloo_neo.py's own arguments.
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "train" / "src"))

import train_rloo_neo

_ATTN = ["q_proj", "k_proj", "v_proj", "o_proj"]
_MLP = ["gate_proj", "up_proj", "down_proj"]
_SCOPES = {"attn": _ATTN, "mlp": _MLP, "all": _ATTN + _MLP}


# Split off --lora_targets; return its value and the argv train_rloo_neo should see.
def _split_args(argv):
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument("--lora_targets", choices=sorted(_SCOPES), default="all")
    own, rest = p.parse_known_args(argv)
    return own.lora_targets, rest


def main():
    scope, rest = _split_args(sys.argv[1:])
    # train_rloo_neo reads this module-level list when it builds the LoraConfig and
    # when it checks which weights are pushed to vLLM, so one assignment covers both.
    train_rloo_neo._TARGET_MODULES = list(_SCOPES[scope])
    print(f"lora_targets={scope}: {train_rloo_neo._TARGET_MODULES}", flush=True)
    sys.argv = [sys.argv[0]] + rest
    train_rloo_neo.main()


if __name__ == "__main__":
    main()
