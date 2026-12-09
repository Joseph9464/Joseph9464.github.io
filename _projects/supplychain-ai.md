---
layout: page
title: Autonomous Supply Chain Optimization
short_title: Supply Chain Optimization
field: Forecasting & Stochastic Optimization
description: Probabilistic retail forecasting and capacity-constrained replenishment.
img: /assets/img/research/supplychain-ai.svg
importance: 0.75
---

[**Launch the interactive demo**](https://joseph-supplychain-ai.streamlit.app/) · [Development source](https://github.com/Joseph9464/retail-demand-forecasting/tree/portfolio-ai-2027) · [Verified CI run](https://github.com/Joseph9464/retail-demand-forecasting/actions/runs/48336529207)

## Research question

How do joint empirical demand scenarios affect replenishment decisions under shared supply capacity?

## Forecasting and decision support

The extension uses UCI Online Retail (Chen, 2015, CC BY 4.0), with six training-selected products across three hypothetical fulfillment markets. Direct seven-day forecasts are evaluated chronologically, with separate validation, residual calibration and holdout periods. The inventory controller solves a multi-period scenario LP and executes the first order in a rolling simulation.

## Reproduced results

Nine targeted tests and eighteen policy backtests passed. The source archive contains 541,909 transactions, and the daily panel contains 6,714 observations. Validation selected the moving average; its holdout MAE was 41.65 units versus 50.02 for seasonal naive. The Poisson gradient boosting model produced numerically extreme predictions and was rejected. Empirical P10–P90 coverage was 68.14%, below the nominal 80%.

For the modeled supplier disruption and lost-sale penalty of 3:

| Policy | Hypothetical cost | Fill rate |
| --- | ---: | ---: |
| Moving average | 82,797.99 | 60.70% |
| Deterministic LP | 88,653.04 | 56.76% |
| Stochastic LP | 81,888.90 | 63.42% |

The stochastic controller reduced modeled cost by 1.10% and increased fill rate by 2.73 percentage points versus the moving-average stock policy in this particular case. The normal-capacity case had a much smaller cost reduction of 0.27%.

## Limitations

Recorded purchases are a proxy for demand, and the warehouse network, costs and capacity constraints are hypothetical. This is a single chronological holdout with overlapping forecast windows; no real-world cost or service guarantee is implied. Forecast instability and undercoverage require further work. The original Favorita LightGBM/TFT study is preserved separately and was not rerun by this workflow.

[UCI source](https://archive.ics.uci.edu/dataset/352/online+retail) · [Forecast metrics](https://github.com/Joseph9464/retail-demand-forecasting/blob/portfolio-ai-2027/demo_supplychain/forecast_metrics.json) · [Inventory metrics](https://github.com/Joseph9464/retail-demand-forecasting/blob/portfolio-ai-2027/demo_supplychain/inventory_metrics.json)
