# Baselines: 5 planners at 512 world-model calls per decision

Every planner is a `--planner` setting of `testbed/wm.py` with the same horizon (5 blocks), replanning every block and the same plan cost; `--K` × `--iters` = 512. Success rate (Table 1 of the paper):

| # | Planner | Source | push strong | wind strong | wind true |
|---|---|---|---|---|---|
| 1 | Random shooting, 512 plans | Nagabandi et al. 2018, arXiv:1708.02596 | 0.96 | 0.69 | 0.69 |
| 2 | CEM, 4 iterations of 128 plans, top 10% | Chua et al. 2018, arXiv:1805.12114 | 1.00 | 0.76 | 0.88 |
| 3 | MPPI, 4 iterations of 128 plans, temperature 0.05 | Williams et al. 2015, arXiv:1509.01149 | 0.91 | 0.83 | 0.81 |
| 4 | CEM, 8 iterations of 64 plans (iCEM-style iteration count) | Pinneri et al. 2020, arXiv:2008.06389 | 1.00 | 0.80 | 0.85 |
| 5 | MPPI, 8 iterations of 64 plans (TD-MPC-style) | Hansen et al. 2022, arXiv:2203.04955 | 0.99 | 0.89 | 0.91 |

"strong" is the 3-layer learned world model (validation error 0.05); "true" is the simulator itself.
