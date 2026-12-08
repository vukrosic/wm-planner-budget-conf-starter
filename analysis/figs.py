"""Figures 1-2 and Table 1 numbers from runs/new.jsonl (runs over 10 s dropped)."""
import json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = {r["tag"]: r for r in map(json.loads, open("runs/new.jsonl")) if r["wall_s"] <= 10}
def s(t): return R[t]["success"]
C = {"rs": "#888888", "cem": "#c0392b", "mppi": "#2471a3"}; N = {"rs": "random shooting", "cem": "CEM, 4 iterations", "mppi": "MPPI, 4 iterations"}
B = [32, 128, 512]
fig, axs = plt.subplots(1, 2, figsize=(10, 3.3))
for ax, task in zip(axs, ("push", "wind")):
    for pl in ("rs", "cem", "mppi"):
        ax.plot(B, [s(f"{task}-strong-{pl}-b{b}") for b in B], "o-", c=C[pl], label=f"{N[pl]}, learned model")
        ax.plot(B, [s(f"{task}-true-{pl}-b{b}") for b in B], "s--", c=C[pl], alpha=0.55, mfc="none", label=f"{N[pl]}, true simulator")
    ax.set_xscale("log", base=2); ax.set_xticks(B); ax.set_xticklabels(B)
    ax.set_xlabel("model calls per decision"); ax.set_ylabel("success rate"); ax.set_title(f"({'ab'[task == 'wind']}) {task}", fontsize=10)
axs[0].legend(fontsize=6.8, loc="lower right")
fig.tight_layout(); fig.savefig("figs/fig1_main.png", dpi=150)
fig, axs = plt.subplots(1, 2, figsize=(10, 3.0))
M = ["weak", "mid", "base", "strong", "true"]
for ax, task in zip(axs, ("push", "wind")):
    for j, pl in enumerate(("rs", "cem", "mppi")):
        ax.bar([i + (j - 1) * 0.27 for i in range(5)], [s(f"{task}-{m}-{pl}-b512") for m in M], 0.27, color=C[pl], label=N[pl])
    ax.set_xticks(range(5)); ax.set_xticklabels([f"{m}\n{R[f'{task}-{m}-rs-b32']['val_loss']:.2f}" if m != "true" else "true\n0" for m in M])
    ax.set_ylabel("success at 512 calls"); ax.set_title(f"({'ab'[task == 'wind']}) {task}: model (validation error)", fontsize=10)
axs[0].legend(fontsize=7)
fig.tight_layout(); fig.savefig("figs/fig2_models.png", dpi=150)
for task in ("push", "wind"):
    for m in ("base", "strong", "true"):
        print(task, m, "rs", s(f"{task}-{m}-rs-b512"), " ".join(f"{pl}{it}:{s(f'{task}-{m}-{pl}-b512' + ('' if it == 4 else f'-i{it}'))}" for pl in ("cem", "mppi") for it in (2, 4, 8, 16)))
