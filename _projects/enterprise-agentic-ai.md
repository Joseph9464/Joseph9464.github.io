---
layout: page
title: Enterprise Agentic AI Platform
short_title: Enterprise Agentic AI
field: AI Engineering & Information Retrieval
description: Evidence-grounded document intelligence with a reproducible retrieval benchmark.
img: /assets/img/research/enterprise-agentic-ai.svg
importance: 0
---

[**Launch the interactive demo**](https://joseph-enterprise-ai.streamlit.app/) · [Source code](https://github.com/Joseph9464/faq-chatbot) · [Evaluation protocol](https://github.com/Joseph9464/faq-chatbot/blob/main/docs/benchmark.md)

## Research question

How do sparse retrieval, dense embeddings, reciprocal rank fusion and reranking compare on a held-out question answering benchmark? Can a bounded workflow return traceable evidence and abstain when evidence is insufficient?

## Published implementation

The full local platform combines Python, FastAPI, LangGraph, Qdrant and SQLite. It supports document ingestion, source locators, four retrieval strategies, extractive answers, workflow traces, and controlled read-only analysis of a separate synthetic sales database. Optional local LLM generation remains to be validated end to end.

The public Streamlit demonstration runs the original BM25 retrieval and LangGraph workflow on a fixed fictional handbook. It provides citations, abstention and benchmark results without uploads, dense models, SQL execution or LLM generation.

## Scientific evaluation

The benchmark uses 607 paragraphs and 108 queries, including 48 answerable queries, from a documented SQuAD 2.0 sample and fictional out-of-scope questions. Training, tuning and holdout articles are separated.

| Method | Recall@5 | nDCG@5 |
| --- | ---: | ---: |
| BM25 | 93.75% | 0.880 |
| Dense | 43.75% | 0.335 |
| Hybrid | 91.67% | 0.733 |
| Hybrid + reranking | 25.00% | 0.165 |

BM25 retrieved the gold passage for 45 of 48 answerable questions. The published CI run passed 50 automated tests.

## Limitations and next questions

Retrieval recall does not measure answer accuracy. Answerable exact match was zero for all four methods; best answerable token F1 was 0.126. The dense and reranking models were trained from random initialization on a small sample. Future work includes evaluating pretrained models, improving answer span selection and validating generated answers. The public demo is a limited research prototype, not a production system.

[Benchmark artifacts](https://github.com/Joseph9464/faq-chatbot/tree/main/evaluation) · [CI run](https://github.com/Joseph9464/faq-chatbot/actions/runs/48315109747)
