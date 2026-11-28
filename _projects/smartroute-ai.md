---
layout: page
title: SmartRoute AI
short_title: SmartRoute AI
field: Combinatorial Optimization
description: Travel-time prediction and capacitated vehicle routing.
img: /assets/img/research/smartroute-routes.png
importance: 3
---

## Research question

How can travel-time estimates guide capacitated routes, and how should a complete route plan be compared with a constructive baseline?

## Published implementation

OR-Tools minimizes predicted travel time under a fixed traffic and weather scenario. Every customer is visited once, routes start and end at the depot, and vehicle loads stay within capacity. An independent checker validates completeness before computing a gain against nearest neighbor.

The forecasting pipeline selects among linear regression, random forest and gradient boosting on a validation set, then evaluates the winner on held-out data. FastAPI and React connect the workflow to Leaflet. Haversine distances and geometric segments represent approximate distances and visit order.

## Reproduced regression case

The published test case has **four customers** with demands 4, 4, 6 and 6, and **two vehicles** of capacity 10 each. Nearest neighbor leaves a customer unserved. A feasible solution serves all **20 demand units**. The incomplete baseline provides no meaningful percentage improvement.

<figure>
  <img src="{{ '/assets/img/research/smartroute-routes.png' | relative_url }}" class="img-fluid" alt="Two depot routes serving four customers on a synthetic benchmark line" loading="lazy">
  <figcaption>A feasible solution reproduced on the published regression fixture. Node positions are synthetic.</figcaption>
</figure>

## Limitations and next questions

The released workflow uses synthetic data and fixed scenarios. The search provides checked feasibility within the explored plans. The roadmap covers time windows, exact methods and paired evaluation on realized travel times. The released version described here has no scientific report.

[Source code](https://github.com/Joseph9464/smartroute-ai) · [Published regression case](https://github.com/Joseph9464/smartroute-ai/blob/1dfb79f61e369276280d3860ce048780e7e85822/backend/tests/test_phase_one.py) · [Roadmap](https://github.com/Joseph9464/smartroute-ai/blob/main/ROADMAP.md)
