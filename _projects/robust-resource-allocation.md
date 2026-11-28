---
layout: page
title: Robust Multi-Period Resource Allocation
short_title: Robust Resource Allocation
field: Robust and Stochastic Optimization
description: Shared resource planning under uncertain demand.
img: /assets/img/research/resource-allocation.png
importance: 1
---

## Research question

How should a planner allocate limited resources across requests and periods when demand can change and reconfiguration carries a cost?

## Formulation and methods

The model uses nonnegative flows, binary link activations and unmet demand. Capacity and compatibility constrain the flows. Demand balance rules out surplus service, and absolute changes in allocations connect consecutive periods. The operational variant adds isolation, bandwidth, elastic capacity and service requirements after losing one failure domain.

The Python implementation compares deterministic mixed-integer optimization, interval and budgeted robustness, two-stage stochastic reservations, rolling horizon, and greedy and local-search baselines. Pyomo, HiGHS and an independent feasibility checker support the experiments.

## Experimental results

Seven policies completed 30 shared held-out synthetic trajectories across three infrastructure seeds. Under the common scoring rule, the rolling horizon achieved mean realized net value **470.12**, while the stochastic and interval-robust fixed plans achieved **441.09** and **428.95** respectively. Rolling horizon observes current demand before deciding. The comparison therefore reflects decision timing as well as model choice.

<figure>
  <img src="{{ '/assets/img/research/resource-allocation.png' | relative_url }}" class="img-fluid" alt="Boxplots of realized net value for seven resource allocation policies" loading="lazy">
  <figcaption>Distribution of realized net value in the archived synthetic benchmark.</figcaption>
</figure>

## Limitations and next questions

The data are synthetic and results cover three infrastructures. Deployment would need calibrated demand and cost models, stronger tail validation and an explicit comparison at equal levels of information and recourse. The failure model covers one domain without rerouting.

[Source code](https://github.com/Joseph9464/robust-resource-allocation) · [Scientific report](https://github.com/Joseph9464/robust-resource-allocation/blob/main/docs/report.pdf) · [Benchmark table](https://github.com/Joseph9464/robust-resource-allocation/blob/main/results/benchmark/summary.csv) · [Experimental protocol](https://github.com/Joseph9464/robust-resource-allocation/blob/main/docs/experimental_protocol.md)
