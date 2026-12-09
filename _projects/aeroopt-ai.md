---
layout: page
title: AeroOpt-AI
short_title: AeroOpt-AI
field: Industrial AI & Mathematical Optimization
description: Remaining useful life prediction and capacity-constrained maintenance scheduling.
img: /assets/img/research/aeroopt-ai.svg
importance: 0.5
---

[**Launch the interactive demo**](https://joseph-aeroopt-ai.streamlit.app/) · [Development source](https://github.com/Joseph9464/AeroOpt-AI/tree/portfolio-ai-2027) · [Verified CI run](https://github.com/Joseph9464/AeroOpt-AI/actions/runs/48329832836)

## Research question

How can uncertainty in remaining useful life forecasts inform constrained maintenance decisions?

## Predictive intelligence

The pipeline compares six predictors, including Random Forest, XGBoost and a causal LSTM. Engine-grouped cross-validation selects Random Forest on FD001; independent calibration constructs predictive intervals. Zero-shot evaluation on 100 FD003 engines yields MAE 29.25 cycles, RMSE 36.67 cycles and empirical coverage 90%. The mean interval width is 106.01 cycles; lower-bound violations occur on 10% of test engines.

## Decision-making and simulation

A rolling MILP models workshop occupancy and soft deadlines. The conservative policy uses the predictive lower bound. Thirty simulations compare three policies across five paired seeds and two workshop capacities, using simulated degradation trajectories, eight assets and a 180-day horizon.

| Policy | Mean hypothetical cost | Mean failures | Availability |
| --- | ---: | ---: | ---: |
| Periodic | 31,500 | 0 | 97.38% |
| Point MILP | 82,500 | 1.4 | 98.76% |
| Conservative MILP | 16,600 | 0 | 98.64% |

The conservative policy reduces mean simulated cost by 47.3% relative to periodic maintenance in these settings. Eight targeted tests and the dashboard smoke tests passed in the documented CI run.

## Limitations

NASA C-MAPSS contains simulated turbofan degradation, not operational fleet measurements. The costs, workshop capacities and repair rules are hypothetical. The intervals remain wide, the MILP uses soft deadlines, and the number of paired seeds is small. Zero observed failures is not a safety guarantee. This is a research prototype, not a certified aviation maintenance system.

[Predictive metrics](https://github.com/Joseph9464/AeroOpt-AI/blob/portfolio-ai-2027/demo/v2_metrics.json) · [Simulation metrics](https://github.com/Joseph9464/AeroOpt-AI/blob/portfolio-ai-2027/demo/simulation_summary.json)
