# Model card — Credit

**Status:** frozen educational benchmark, not production validated.

**Source:** [UCI dataset 350](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients); CC BY 4.0 (see source for attribution).
**Artifact:** [v0.2.0 model release](https://github.com/faizan200991/DataForge-ML/releases/tag/v0.2.0); SHA-256 `72a9999b14f29483e1828e80050c387b838b04422fa3c6402e65a11b0b991452`.
**Model:** hist_gradient; 3-fold training CV average precision, non-dummy selection, tuned.

**Positive class (1):** default. Class 0 is the negative class. Threshold 0.5; score is not necessarily a calibrated probability.

**Data:** 29,098 cleaned records; 23,278 train; 5,820 held-out test. Stratified split.

## Held-out source benchmark

| Metric | Value |
|---|---:|
| Accuracy | 0.7735 |
| Balanced Accuracy | 0.7102 |
| Precision | 0.4802 |
| Recall | 0.5987 |
| F1 | 0.5330 |
| Roc Auc | 0.7753 |
| Average Precision | 0.5459 |
| Dummy Test Average Precision | 0.2158 |

## Input features

`x1`, `x6`, `x7`, `x8`, `x9`, `x10`, `x11`, `x12`, `x13`, `x14`, `x15`, `x16`, `x17`, `x18`, `x19`, `x20`, `x21`, `x22`, `x23`.

[Exact input schema](../docs/benchmarks/credit/schema.json) · [Full metrics](../docs/benchmarks/credit/test_metrics.json).

## Intended use and limitations

Reproducible ML education and synthetic integration examples only. Historical Taiwanese credit-card data. Identifiers and explicit demographic features excluded; proxy bias and fairness remain untested. No actual credit decisions, eligibility, financial advice or personal information.
