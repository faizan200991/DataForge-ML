# Model card — Maintenance

**Status:** frozen educational benchmark, not production validated.

**Source:** [UCI dataset 601](https://archive.ics.uci.edu/dataset/601/ai4i); CC BY 4.0 (see source for attribution).
**Artifact:** [v0.2.0 model release](https://github.com/faizan200991/DataForge-ML/releases/tag/v0.2.0); SHA-256 `8b710141043a24cf04555fc63c9f7e79b75c86d4076890e68d2cc37495de26c4`.
**Model:** hist_gradient; 3-fold training CV average precision, non-dummy selection, tuned.

**Positive class (1):** machine failure. Class 0 is the negative class. Threshold 0.5; score is not necessarily a calibrated probability.

**Data:** 10,000 cleaned records; 8,000 train; 2,000 held-out test. Stratified split.

## Held-out source benchmark

| Metric | Value |
|---|---:|
| Accuracy | 0.9790 |
| Balanced Accuracy | 0.8827 |
| Precision | 0.6625 |
| Recall | 0.7794 |
| F1 | 0.7162 |
| Roc Auc | 0.9691 |
| Average Precision | 0.8329 |
| Dummy Test Average Precision | 0.0340 |

## Input features

`type`, `air_temperature`, `process_temperature`, `rotational_speed`, `torque`, `tool_wear`.

[Exact input schema](../docs/benchmarks/maintenance/schema.json) · [Full metrics](../docs/benchmarks/maintenance/test_metrics.json).

## Intended use and limitations

Reproducible ML education and synthetic integration examples only. AI4I source is synthetic. Failure-type indicators and identifiers excluded. No validation on actual machines; never use for safety alarms, equipment shutdowns or maintenance decisions.
