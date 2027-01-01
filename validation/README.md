# External phishing evaluation — LegitPhish v2

[Dataset](https://data.mendeley.com/datasets/hx4m73v2sf/2), DOI 10.17632/hx4m73v2sf.2, CC BY 4.0. Aggregate-only report from the maintainer run. [JSON](legitphish-v2.json) contains dataset and frozen model fingerprints. No raw URLs are published.

Of 101,219 source rows, 63,254 remain after cleaning and original-source domain exclusion. There are 62,979 positive labels and 275 negative labels. The frozen threshold was 0.5; no retraining or tuning was performed.

| Metric | External result |
|---|---:|
| Accuracy | 99.50% |
| Always-positive baseline accuracy | 99.57% |
| Balanced accuracy | 55.22% |
| False-positive rate | 89.45% (246/275) |
| Recall | 99.89% |
| ROC-AUC | 98.29% |
| HTTPS subgroup false-positive rate | 89.34% (243/272) |

**Decision:** not suitable for security decisions. The high accuracy reflects the severe class imbalance. Domain exclusion does not establish source independence, and the small legitimate subset does not represent general traffic. Do not tune on this test set and then report it as independent; use fresh grouped validation and test data for a successor model. HTTPS ablation and calibration remain future work. Do not visit dataset URLs.
