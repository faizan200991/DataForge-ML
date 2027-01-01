# Model card — Shoppers

**Status:** frozen educational benchmark, not production validated.

**Source:** [UCI dataset 468](https://archive.ics.uci.edu/dataset/468/online); CC BY 4.0 (see source for attribution).
**Artifact:** [v0.2.0 model release](https://github.com/faizan200991/DataForge-ML/releases/tag/v0.2.0); SHA-256 `f01b71f25edf4fc94daaf6aa6ff6bb9695b709240efd984212ced76232cc1489`.
**Model:** hist_gradient; 3-fold training CV average precision, non-dummy selection, tuned.

**Positive class (1):** purchase. Class 0 is the negative class. Threshold 0.5; score is not necessarily a calibrated probability.

**Data:** 12,205 cleaned records; 9,764 train; 2,441 held-out test. Stratified split.

## Held-out source benchmark

| Metric | Value |
|---|---:|
| Accuracy | 0.6887 |
| Balanced Accuracy | 0.7088 |
| Precision | 0.2994 |
| Recall | 0.7382 |
| F1 | 0.4260 |
| Roc Auc | 0.7863 |
| Average Precision | 0.3661 |
| Dummy Test Average Precision | 0.1565 |

## Input features

`administrative`, `administrative_duration`, `informational`, `informational_duration`, `productrelated`, `productrelated_duration`, `bouncerates`, `exitrates`, `specialday`, `month`, `operatingsystems`, `browser`, `region`, `traffictype`, `visitortype`, `weekend`.

[Exact input schema](../docs/benchmarks/shoppers/schema.json) · [Full metrics](../docs/benchmarks/shoppers/test_metrics.json).

## Intended use and limitations

Reproducible ML education and synthetic integration examples only. Historical session-level UCI data; not validated on current stores. PageValues excluded to reduce leakage. No causal marketing conclusions, customer profiling or production personalization.
