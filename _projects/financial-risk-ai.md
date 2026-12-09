---
layout: page
title: Explainable Financial Risk & Fraud Intelligence
short_title: Financial Risk Intelligence
field: Financial Machine Learning & Explainability
description: Calibrated classification, temporal fraud evaluation and aggregate model diagnostics.
img: /assets/img/research/financial-risk-ai.svg
importance: 0.9
---

[**Launch the interactive demo**](https://joseph-financial-risk-ai.streamlit.app/) · [Development source](https://github.com/Joseph9464/credit-scoring-api/tree/portfolio-ai-2027) · [Verified CI run](https://github.com/Joseph9464/credit-scoring-api/actions/runs/48338941529)

## Research question

How do probability calibration and validation-derived review thresholds affect historical classification benchmarks for credit default and card fraud?

## Method

The pipeline compares logistic regression and histogram gradient boosting, uses separate fitting, calibration, validation and test partitions, and evaluates fraud using chronological splits. Global permutation importance, reliability diagnostics, aggregate group audits and score PSI complement the performance metrics. The dashboard displays aggregate research results only.

## Verified results

Eight targeted tests and smoke tests for both dashboard views passed. Gradient boosting was selected on validation for both benchmarks.

| Held-out metric | Credit default | Card fraud |
| --- | ---: | ---: |
| ROC AUC | 0.7766 | 0.9786 |
| Average precision | 0.5473 | 0.7451 |
| Calibrated Brier score | 0.136192 | 0.000549 |
| Recall at frozen threshold | 48.53% | 82.67% |
| Precision at frozen threshold | 55.90% | 13.33% |

For fraud, the frozen threshold flagged 62 of 75 positive test labels and 403 legitimate transactions, while missing 13 positives. The held-out review rate was 0.82%. This illustrates the trade-off between rare-event recall and false positives.

## Limitations

Historical benchmark data do not establish current financial performance. The fraud dataset spans only two days, and the credit split is not temporal. Aggregate group audits and feature importance are not causal explanations or proof of fairness or legal compliance. No individual applicant or transaction is scored by the dashboard; no real decisions are made.

[UCI source](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients) · [Fraud source](https://www.openml.org/d/1597) · [Credit metrics](https://github.com/Joseph9464/credit-scoring-api/blob/portfolio-ai-2027/demo_risk/credit_metrics.json) · [Fraud metrics](https://github.com/Joseph9464/credit-scoring-api/blob/portfolio-ai-2027/demo_risk/fraud_metrics.json)
