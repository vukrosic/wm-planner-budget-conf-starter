# Research direction

- Question (one sentence): At an equal number of model calls, which planner (random shooting, CEM, MPPI) wins with a learned world model versus the true one?
- One-sentence result: Random shooting wins at 32 calls, CEM and MPPI from 128 on, with the same ranking for learned and true dynamics; on wind a learned model with MPPI beats the true simulator with random shooting.
- Findings (numbers, runs, how they were checked): 126 runs on push and wind: 5 world models (validation error 0.05-0.43) and the true simulator × 3 planners × budgets 32/128/512, plus 2-16 iterations at 512. At 32 calls random shooting 0.81 against CEM 0.66 and MPPI 0.55 (strong model, push). At 512 calls on wind: learned model + MPPI 8 iterations 0.89, true simulator + random shooting 0.69. Gains of the best iterative planner over random shooting: +0.20 learned, +0.22 true (wind). Models with error above 0.3 stay at or below 0.10 success. 12 runs rerun exactly by `reproduce.sh`.
- Who it is for (one sentence): Anyone building model-based agents who must choose a planner and a compute budget per decision.
- What is not shown yet: budgets above 512, longer horizons, pixel and latent world models, gradient-based planners.
