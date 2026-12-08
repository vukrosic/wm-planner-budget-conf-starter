<!-- starter-top:start -->
# Iterative Planners Beat Random Shooting on Learned World Models Above 128 Calls

**Paper starter** · World models for planning · no GPU needed · reproduce check: 12 runs of about 10 s each on a laptop CPU

![Main result](figs/fig1_main.png)

**Question:** At an equal number of model calls, which planner (random shooting, CEM, MPPI) wins with a learned world model versus the true one?

**Result:** Random shooting wins at 32 calls, CEM and MPPI from 128 on, with the same ranking for learned and true dynamics; on wind a learned model with MPPI beats the true simulator with random shooting.

[Read the paper (PDF)](PAPER.pdf) · [Next experiments](direction/IDEAS.md) · [Closest papers](direction/LITERATURE.md) · [Baselines](baselines/README.md)

## Take this starter

Click **Fork** at the top right. The copy is yours to run, change and write up. [See who else is working on it](https://github.com/vukrosic/wm-planner-budget-conf-starter/forks).

## Start in 60 seconds

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/vukrosic/wm-planner-budget-conf-starter?quickstart=1)

This opens the repo in your browser with everything installed. Then run `./reproduce.sh` in the terminal.

On your own computer:

```bash
git clone https://github.com/vukrosic/wm-planner-budget-conf-starter
cd wm-planner-budget-conf-starter
pip install -r requirements.txt
./reproduce.sh
```

## Your first experiment

Each run takes 1-9 s on one CPU thread. Base command: `python3 testbed/wm.py --task wind --depth 3 --episodes 192 --planner mppi --K 64 --iters 8 --tag NAME --out runs/ideas.jsonl`.

**Larger budgets.** 2,048 calls (`--K 256 --iters 8`) with `--episodes 96` to stay under 10 s. Does an iterative planner start to exploit model errors, so that the learned-model curve bends down while the true-model curve keeps rising?

Write down which result you expect before you run it. More questions: [direction/IDEAS.md](direction/IDEAS.md).

## Paste this into your AI

```text
I am working on the research starter in this repo: "Iterative Planners Beat Random Shooting on Learned World Models Above 128 Calls".
1. Read README.md, PAPER.md, direction/DIRECTION.md and direction/IDEAS.md.
2. Run ./reproduce.sh and check that every run matches its expected result. If one does not, stop and tell me.
3. Explain the main result to me in 3 plain sentences and show the main table.
4. Take question 1 from direction/IDEAS.md. Before running anything, write down which result would support it and which would reject it.
5. Run it on CPU, each run 10 seconds or less. Save the rows to runs/ideas.jsonl. Do not change the settings that grid.jsonl uses.
6. Show me the new numbers next to the paper's numbers in one table, and tell me in one sentence what we learned.
```

## About this starter

<!-- starter-top:end -->
With a fixed number of world-model calls per decision, random shooting is the best planner at 32 calls, and CEM or MPPI win from 128 calls on, with a learned world model and with the true simulator alike. On the wind task, a learned model with MPPI beats the true simulator with random shooting (0.89 against 0.69 at 512 calls). No planner helps a model with validation error above 0.3. Paper: `PAPER.pdf` (source `PAPER.md`).

Simple one sentence explanation: if you can afford more than about 100 model calls per decision, spend them on an iterative planner like CEM or MPPI, because a better planner can matter more than a perfect model.

| Path | What it is |
|---|---|
| `testbed/world.py` | Five small 2D control tasks in numpy (push and wind are used here), scripted experts, test episodes. |
| `testbed/wm.py` | World model (MLP predicting the state change per 5-step action block), training, validation scores, and random-shooting / CEM / MPPI planning with a learned or the true model; one JSON row per run. |
| `runs/new.jsonl` | All 126 runs (1-9 s each). `runs/jobs1.jsonl`-`jobs3.jsonl` list the main grid, the 512-call runs and the iteration sweep. |
| `analysis/` | `run_many.py` (runs a job list), `figs.py` (Figures 1-2, Table 1 numbers), `make_grid.py`, `check_repro.py`. |
| `baselines/README.md` | The 5 planners and their scores. |
| `direction/` | `DIRECTION.md`, `IDEAS.md` (next runs with commands), `LITERATURE.md` (closest papers). |
| `reproduce.sh` | Reruns the 12 runs of `grid.jsonl` (1-7 s each on one CPU thread) and checks success and validation error. |

```bash
pip install -r requirements.txt
./reproduce.sh                                   # 12 runs, about 30 s
python3 analysis/run_many.py runs/jobs1.jsonl runs/new.jsonl && python3 analysis/run_many.py runs/jobs2.jsonl runs/new.jsonl --procs 1 && python3 analysis/figs.py
python3 paper/build_pdf.py "$PWD"                # PAPER.md -> PAPER.pdf
```

Small scale: MLP world models up to 34k parameters, 4-number states, 192 test episodes per run, one CPU thread per run.

<!-- starter-footer:start -->

## Talk to others working on it

- Free AI researcher Discord: https://discord.gg/6AbXGpKTwN
- AI Research School on Skool: https://www.skool.com/become-ai-researcher-2669

<!-- starter-footer:end -->
