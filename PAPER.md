# Iterative Planners Beat Random Shooting on Learned World Models Above 128 Calls

## Abstract

A model-based agent plans inside a learned world model with a fixed budget of calls per decision. Pinneri et al. (2020) made the cross-entropy method (CEM) sample-efficient; we ask which planner should spend a fixed budget, with a learned model and with the true simulator. On two small 2D pushing tasks, five MLP world models of graded validation error and the true simulator plan with random shooting, CEM and MPPI at 32, 128 and 512 calls per decision (126 runs). At 32 calls random shooting wins with both (0.81 against 0.66 and 0.55 for the best learned model on push). From 128 calls on, CEM matches or beats random shooting for every model that plans at all, and so does MPPI with 8 iterations at 512 calls. On wind, the best learned model with MPPI (0.83 at 4 iterations, 0.89 at 8) beats the true simulator with random shooting (0.69). No planner rescues a model with validation error above 0.3.

![](figs/fig1_main.png)

**Figure 1.** Success rate against the number of world-model calls per decision for three planners. Solid lines: the best learned world model (3-layer MLP, validation error 0.05). Dashed lines: the same planner with the true simulator. Random shooting is best at 32 calls; CEM and MPPI overtake it at 128, with the learned and the true model alike.

## 1 Introduction

Model predictive control with a learned world model has two parts: the model and the optimiser that searches over action sequences inside it. Work on world models usually fixes the optimiser (random shooting in Nagabandi et al. 2018, CEM in PETS by Chua et al. 2018, MPPI in TD-MPC by Hansen et al. 2022) and varies the model. A stronger optimiser could in principle exploit model errors and do worse with a learned model than with the true one, and at a small budget an iterative optimiser has too few samples per iteration.

We measure both effects at equal cost. The budget is the number of world-model calls per decision (plans × iterations); every planner gets the same budget, horizon and replanning schedule. We plan with five learned models whose validation error spans 0.05 to 0.43 and with the true simulator, so the gap between learned and true dynamics is visible for every planner and budget.

Contributions. (1) The best planner depends on the budget: random shooting at 32 calls, CEM or MPPI from 128 on. (2) The ranking is the same with learned and true dynamics; we see no sign that iterative planners exploit model errors at these budgets. (3) A better planner can be worth more than a perfect model: on wind the learned model with MPPI beats the true simulator with random shooting by 0.14-0.20. (4) Planner choice does not help models with validation error above 0.3.

## 2 Setup

Tasks (`testbed/world.py`). push: a dot (the agent) pushes a disk to a goal position on a unit table. wind: the same, but the disk also drifts around the table's centre. The state is 4 numbers; an action is 2 numbers held for 5 environment steps (one block); an episode lasts 14 blocks and succeeds if the disk ends within 0.06 of the goal. 192 fixed report episodes per task.

World models (`testbed/wm.py`). An MLP maps the normalised state and action to the change of the state over one block, trained on 300 logged trajectories (half smooth random actions, half a noisy expert) with Adam. Five models: weak (300 training steps), mid (600), base (1,500; 18k parameters), strong (3 layers, 1,500 steps; 34k parameters) and the true simulator. One-step validation errors (in units of the validation set's change variance) are 0.43, 0.36, 0.19, 0.05 on push and 0.36, 0.30, 0.18, 0.05 on wind.

Planners. All plan 5 blocks ahead, run the first block and replan; the plan cost is the true task cost of the final predicted state plus half the mean cost along the path. Random shooting draws all K plans uniformly and keeps the best. CEM refits a Gaussian to the best 10% of plans each iteration. MPPI reweights plans by exp(−cost/0.05) and moves the mean. With I iterations the planner draws K = budget / I plans per iteration; the default is I = 4.

Runs. 2 tasks × 5 models × 3 planners × 3 budgets (90 runs), plus I ∈ {2, 8, 16} for CEM and MPPI at 512 calls with the base, strong and true models (36 runs). All 126 runs took 1-9 s. With 192 episodes the binomial standard deviation near 0.5 is 0.036; all runs share the same episodes.

## 3 Results

| Planner at 512 calls | push base | push strong | push true | wind base | wind strong | wind true |
|---|---|---|---|---|---|---|
| 1. Random shooting (Nagabandi et al. 2018) | 0.74 | 0.96 | **1.00** | 0.44 | 0.69 | 0.69 |
| 2. CEM, 4 iterations (Chua et al. 2018) | 0.84 | **1.00** | **1.00** | **0.58** | 0.76 | 0.88 |
| 3. MPPI, 4 iterations (Williams et al. 2015) | 0.87 | 0.91 | 0.96 | 0.53 | 0.83 | 0.81 |
| 4. CEM, 8 iterations (Pinneri et al. 2020) | 0.84 | **1.00** | **1.00** | 0.44 | 0.80 | 0.85 |
| 5. MPPI, 8 iterations (Hansen et al. 2022) | **0.94** | 0.99 | **1.00** | 0.49 | **0.89** | **0.91** |

**Table 1.** Success rate with 512 world-model calls per decision for the base (validation error 0.19) and strong (0.05) learned models and the true simulator. Bold: best per column. Rows 4 and 5 use the iteration counts of iCEM-style and TD-MPC-style planners inside our planner code.

### 3.1 The best planner depends on the budget

At 32 calls, CEM and MPPI with 4 iterations get only 8 plans per iteration, and random shooting beats both for the strong and true models on both tasks (the base model on wind ties at 0.26-0.28): 0.81 against 0.66 (CEM) and 0.55 (MPPI) for the strong model on push, 0.87 against 0.71 and 0.58 with the true simulator (Figure 1). At 128 calls the order flips for CEM on both tasks (strong model: 0.99 against 0.93 on push, 0.76 against 0.64 on wind). Random shooting gains little from 128 to 512 calls on wind (0.64 to 0.69 learned, 0.70 to 0.69 true), while MPPI keeps gaining (0.72 to 0.83 learned).

### 3.2 Learned and true models rank planners the same way

In five of the six (task, budget) cases, the planner that is worst with the true simulator is also worst with the strong learned model; the exception is wind at 32 calls, where CEM and MPPI differ by 0.01. On push the full order agrees at 128 and 512 calls. The gain of the best iterative planner over random shooting at 512 calls is as large with learned dynamics as with true dynamics: +0.20 for the strong model and +0.22 for the true simulator on wind (MPPI with 8 iterations), +0.20 for the base model on push. We see no case where an iterative planner loses to random shooting with the strong learned model but wins with the true simulator, so at these budgets the planner does not exploit model error enough to change the choice.

### 3.3 A planner can be worth more than a perfect model

On wind, the strong learned model with MPPI reaches 0.83 (4 iterations) and 0.89 (8 iterations), against 0.69 for the true simulator with random shooting at the same 512 calls. On push, the base model with MPPI (8 iterations, 0.94) is within 0.02 of the strong model with random shooting (0.96), although its validation error is almost four times higher.

### 3.4 Limits of both levers

Models with validation error above 0.3 (weak and mid) stay at or below 0.10 success for every planner and budget (Figure 2). Iterations matter for MPPI: with 2 iterations at 512 calls it falls to 0.64 (strong model) and 0.68 (true) on push, below random shooting; 8 iterations are best or within 0.06 of best in all six cases. CEM is flat between 2 and 16 iterations on push (0.82-1.00) but drops from 0.58 to 0.44 on wind with the base model when going from 4 to 8 iterations.

## 4 Related work

Random-shooting MPC with learned MLP dynamics follows Nagabandi et al. (2018); PETS (Chua et al. 2018) found CEM to learn faster than random shooting; Wang et al. (2019) benchmark both and compare learned to ground-truth dynamics. MPPI comes from Williams et al. (2015) and is the planner of TD-MPC (Hansen et al. 2022). Pinneri et al. (2020) make CEM sample-efficient with coloured noise and memory across steps. Singh (2026) argues that latent world models encode information their planners cannot use. We compare the three standard planners at equal model calls across graded model quality, in a setting where each run takes seconds.

## 5 Limits and open questions

Two tasks with a 4-number state, a 5-block horizon, MLP world models up to 34k parameters, 192 episodes per run, one run per cell, CPU only. Larger budgets, longer horizons, pixel inputs and gradient-based planners are untested; with much larger budgets an iterative planner may start exploiting model errors. `direction/IDEAS.md` lists next runs.

## References

- Nagabandi, A., Kahn, G., Fearing, R. S., and Levine, S. Neural network dynamics for model-based deep reinforcement learning with model-free fine-tuning. arXiv:1708.02596, 2018.
- Chua, K., Calandra, R., McAllister, R., and Levine, S. Deep reinforcement learning in a handful of trials using probabilistic dynamics models. arXiv:1805.12114, 2018.
- Williams, G., Aldrich, A., and Theodorou, E. A. Model predictive path integral control using covariance variable importance sampling. arXiv:1509.01149, 2015.
- Pinneri, C., Sawant, S., Blaes, S., Achterhold, J., Stueckler, J., Rolinek, M., and Martius, G. Sample-efficient cross-entropy method for real-time planning. arXiv:2008.06389, 2020.
- Hansen, N., Wang, X., and Su, H. Temporal difference learning for model predictive control. arXiv:2203.04955, 2022.
- Wang, T., Bao, X., Clavera, I., Hoang, J., Wen, Y., Langlois, E., Zhang, S., Zhang, G., Abbeel, P., and Ba, J. Benchmarking model-based reinforcement learning. arXiv:1907.02057, 2019.
- Singh. The objective is the bottleneck: Latent world models encode what their planners cannot use. arXiv:2608.12959, 2026.
- Kingma, D. P. and Ba, J. Adam: A method for stochastic optimization. arXiv:1412.6980, 2014.

## Appendix A: All models at 512 calls

![](figs/fig2_models.png)

**Figure 2.** Success at 512 calls per decision for each world model (validation error under the name) and planner (4 iterations for CEM and MPPI). Weak and mid models fail with every planner.
