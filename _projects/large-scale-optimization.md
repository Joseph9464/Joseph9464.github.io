---
layout: page
title: Large-Scale Optimization Algorithms for Machine Learning
short_title: Large-Scale Optimization
field: Numerical Algorithms
description: Numerical optimization methods under controlled conditioning and computational budgets.
img: /assets/img/research/numerical-optimization.png
importance: 2
---

## Research question

How do conditioning, oracle budgets and problem structure affect the performance of optimization methods used in machine learning?

## Formulation and methods

The strongly convex benchmark is a quadratic with a prescribed positive spectrum and an analytical minimizer. Its Hessian is applied through two Householder reflections and a diagonal scaling. Other problems include ridge, LASSO, regularized logistic regression and masked image reconstruction.

The NumPy and SciPy implementation compares gradient descent, Armijo backtracking, Heavy Ball, Nesterov and Triple Momentum, alongside proximal, splitting, quasi-Newton and stochastic methods. CVXPY supplies an independent small LASSO reference.

## Experimental results

At condition number **1,000**, gradient descent had a median gap of **0.132** after **1,200** gradient calls. Heavy Ball, Nesterov and Triple Momentum reached the floating-point precision regime on those cases. The structured scaling experiment reached **100,000 variables**. The two proximal image reconstructions achieved **22.26 dB** mean PSNR against **12.50 dB** for zero filling.

<figure>
  <img src="{{ '/assets/img/research/numerical-optimization.png' | relative_url }}" class="img-fluid" alt="Log-scale chart of quadratic objective gap against condition number for four methods" loading="lazy">
  <figcaption>Final objective gap by condition number in the archived benchmark.</figcaption>
</figure>

## Limitations and next questions

One Householder reflection yields a restricted test family. The benchmark uses three seeds and small regression reference cases. Traced memory excludes some process allocations. Triple Momentum was tested numerically, while direct verification against the original article remained pending in the repository documentation.

[Source code](https://github.com/Joseph9464/large-scale-optimization-ml) · [Scientific report](https://github.com/Joseph9464/large-scale-optimization-ml/blob/main/docs/report.pdf) · [Conditioning data](https://github.com/Joseph9464/large-scale-optimization-ml/blob/main/results/conditioning.csv)
