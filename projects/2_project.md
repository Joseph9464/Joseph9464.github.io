
---
layout: page
title: Large-Scale Optimization for Machine Learning
description: Numerical optimization, convergence analysis and scientific computing for machine learning.
importance: 2
category: research
---

## Overview

This research-oriented project investigates modern
numerical optimization algorithms for convex,
strongly convex, nonsmooth and stochastic
machine learning problems.

## Research objectives

- Implement advanced numerical optimization algorithms.
- Study theoretical and empirical convergence properties.
- Analyze the influence of conditioning.
- Evaluate computational efficiency and scalability.
- Connect mathematical optimization with machine learning.

## Methodology

### First-order and accelerated methods

- Gradient Descent
- Heavy Ball
- Nesterov Accelerated Gradient
- Triple Momentum Method

### Proximal and splitting methods

- ISTA and FISTA
- Douglas-Rachford
- ADMM

### Quasi-Newton methods

- BFGS
- L-BFGS

### Stochastic optimization

- SGD and Mini-batch SGD
- Momentum SGD
- SVRG
- Adam

## Applications

- Strongly convex quadratic optimization
- Ridge regression
- LASSO regression
- Regularized logistic regression
- Image reconstruction

## Experimental results

- Scalability experiments with up to 100,000 variables.
- Comparison of convergence under different conditioning levels.
- Numerical validation using reference solutions.
- LASSO optimality residuals below 4e-9 in median across four methods.
- Experiments on synthetic and public datasets.
- Automated testing and reproducible benchmarks.

## Technologies

Python, NumPy, SciPy, CVXPY, Scikit-learn,
Matplotlib, Pytest, GitHub Actions and LaTeX.

## Research materials

- [GitHub Repository](https://github.com/Joseph9464/large-scale-optimization-ml)
- [Scientific Report](https://github.com/Joseph9464/large-scale-optimization-ml/blob/main/docs/report.pdf)
- [Mathematical Foundations](https://github.com/Joseph9464/large-scale-optimization-ml/blob/main/docs/mathematical_foundations.md)
- [Numerical Experiments](https://github.com/Joseph9464/large-scale-optimization-ml/tree/main/results)

## Limitations and future research

Future directions include broader large-scale benchmarks,
nonconvex optimization and deep learning applications.

External verification of the Triple Momentum implementation
against the original paper remains a validation objective.
