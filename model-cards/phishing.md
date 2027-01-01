# Model card — Phishing

**Status:** frozen educational benchmark, not production validated.

**Source:** [UCI dataset 967](https://archive.ics.uci.edu/dataset/967/phiusil-phishing-url-dataset); CC BY 4.0 (see source for attribution).
**Artifact:** [v0.2.0 model release](https://github.com/faizan200991/DataForge-ML/releases/tag/v0.2.0); SHA-256 `3bb4a573d0b2391aefaf2a94a04817ab1fad913961471e3001ace13c93c01171`.
**Model:** extra_trees; 3-fold training CV average precision, non-dummy selection, tuned.

**Positive class (1):** phishing. Class 0 is the negative class. Threshold 0.5; score is not necessarily a calibrated probability.

**Data:** 59,978 cleaned records; 47,335 train; 12,643 held-out test. Domain-grouped split; 60,000-row source sample.

## Held-out source benchmark

| Metric | Value |
|---|---:|
| Accuracy | 0.9851 |
| Balanced Accuracy | 0.9836 |
| Precision | 0.9996 |
| Recall | 0.9676 |
| F1 | 0.9833 |
| Roc Auc | 0.9974 |
| Average Precision | 0.9982 |
| Dummy Test Average Precision | 0.4560 |

## Input features

`url_length`, `host_length`, `path_length`, `query_length`, `dot_count`, `hyphen_count`, `digit_count`, `at_count`, `percent_count`, `slash_count`, `https`, `subdomain_count`, `has_query`, `host_digit_count`.

[Exact input schema](../docs/benchmarks/phishing/schema.json) · [Full metrics](../docs/benchmarks/phishing/test_metrics.json).

## Intended use and limitations

Reproducible ML education and synthetic integration examples only. Lexical URL features only; no website is visited. HTTPS is a strong shortcut in the source distribution. External false-positive rate is 89.45% (246/275 legitimate URLs); do not block, approve, or classify live websites as safe using this model. External labels and highly skewed sampling limit interpretation.

## External evaluation

[LegitPhish v2 report](../validation/README.md): 63,254 domain-disjoint rows; 99.50% accuracy but 55.22% balanced accuracy, 89.45% false-positive rate. Always-positive baseline accuracy 99.57%. The frozen model was not retrained or threshold-tuned. Domain exclusion does not establish source independence.
