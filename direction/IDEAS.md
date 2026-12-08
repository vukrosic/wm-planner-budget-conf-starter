# Open questions

Each run takes 1-9 s on one CPU thread. Base command: `python3 testbed/wm.py --task wind --depth 3 --episodes 192 --planner mppi --K 64 --iters 8 --tag NAME --out runs/ideas.jsonl`.

1. **Larger budgets.** 2,048 calls (`--K 256 --iters 8`) with `--episodes 96` to stay under 10 s. Does an iterative planner start to exploit model errors, so that the learned-model curve bends down while the true-model curve keeps rising?
2. **Longer horizon.** `--H 10` with the same budget. Random shooting should suffer more from the larger search space.
3. **Ensembles.** `--ens 5 --pen 0.5` with each planner: does an uncertainty penalty matter more for the planners that search harder?
4. **Smooth plans.** `--smooth 0.7` (correlated actions, as in iCEM) for random shooting and CEM at 32 calls, where random shooting wins now.
5. **Other tasks.** `--task small` (10-number state with distractors) and `--task rooms` (a wall), where the planner may need many iterations to get around obstacles.
6. **MPPI temperature.** `--mppi_temp 0.01 0.05 0.2` at 128 and 512 calls; the 2-iteration failure may be a temperature problem.
