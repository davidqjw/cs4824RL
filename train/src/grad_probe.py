"""Measure whether the gradient points in a consistent direction across steps.

Runs 6828133 (additive reward) and 6830808 (gated reward) moved the adapter by
an identical 5.6e-4 relative weight change despite completely different reward
designs. Adam steps each parameter by ~lr regardless of gradient magnitude, so
when the gradient direction is noise the displacement depends only on lr and
step count -- which is exactly what identical displacement under different
rewards looks like. This probe tests that directly.

Per optimizer step it records, over the concatenated LoRA gradient:

    cos_prev        cosine with the previous step's gradient
    coherence       ||sum of unit gradients|| after n steps
    coherence_ratio coherence / sqrt(n)

coherence_ratio is the readout. Summing n unit vectors gives ~sqrt(n) if the
directions are independent and ~n if they agree, so:

    ratio ~ 1          pure noise -- bigger lr only widens the random walk;
                       the fix is a larger batch (more problems per step)
    ratio >> 1         real descent direction -- step size is the limit, so
                       more epochs / higher lr / less LR decay is worth doing

Enable with train_rloo.py --grad_probe. Costs two fp32 copies of the trainable
parameters (~640MB for LoRA r=32 on 7B) and one pass over them per step.
"""

import json

import torch
from transformers import TrainerCallback


class GradProbe(TrainerCallback):

    def __init__(self, model, out_path, stop_after=0):
        self._params = [p for p in model.parameters() if p.requires_grad]
        self._out_path = out_path
        self._stop_after = stop_after
        self._prev = None
        self._sum = None
        self._n = 0
        open(self._out_path, "w").close()

    def on_pre_optimizer_step(self, args, state, control, **kwargs):
        grads = [p.grad for p in self._params if p.grad is not None]
        if not grads:
            return
        norm = torch.sqrt(sum(g.double().pow(2).sum() for g in grads)).item()
        if norm == 0:
            return
        unit = [(g.float() / norm) for g in grads]

        cos_prev = None
        if self._prev is not None:
            cos_prev = float(sum((a.double() * b.double()).sum()
                                 for a, b in zip(unit, self._prev)))

        if self._sum is None:
            self._sum = [u.clone() for u in unit]
        else:
            for s, u in zip(self._sum, unit):
                s += u
        self._n += 1
        coherence = float(torch.sqrt(
            sum(s.double().pow(2).sum() for s in self._sum)))

        self._prev = [u.clone() for u in unit]

        entry = {"step": self._n, "grad_norm": norm, "cos_prev": cos_prev,
                 "coherence": coherence,
                 "coherence_ratio": coherence / self._n ** 0.5}
        with open(self._out_path, "a") as f:
            f.write(json.dumps(entry) + "\n")
        print(f"[grad_probe] step {self._n} cos_prev="
              f"{'n/a' if cos_prev is None else f'{cos_prev:+.4f}'} "
              f"coherence_ratio={entry['coherence_ratio']:.2f} "
              f"(1.0 = noise, {self._n ** 0.5:.1f} = fully coherent)",
              flush=True)

        if self._stop_after and self._n >= self._stop_after:
            control.should_training_stop = True
