# Phishing V2 — experimental evaluation

**Decision: do not promote this candidate.** The deployed baseline is retained solely as an educational benchmark, not a website safety verdict.

## Experiment provenance

- Source commit: `59b7e772e5bf60b953377dc750272bd9014ee9b1`
- UCI PhiUSIIL (dataset 967): 235,795 raw rows; 235,370 cleaned rows.
- Reported domain-grouped splits: 144,015 train, 46,244 validation, 45,111 test rows.
- Six Extra Trees / HistGradientBoosting configurations, with HTTPS ablation and class-weighting variants.
- Selection: maximize validation phishing recall at FPR <= 5%; selected unweighted Extra Trees with all 14 features and threshold 0.1286271441366416.
- External diagnostic: previously examined LegitPhish v2 (DOI 10.17632/hx4m73v2sf.2), after source-domain exclusion, 63,254 URLs across 26,510 domains, only 275 legitimate URLs.

## Results

| Metric | V2 held-out internal | External baseline | External V2 |
| --- | ---: | ---: | ---: |
| Accuracy | 97.24% | 99.50% | 99.57% |
| F1 | 96.66% | 99.75% | 99.78% |
| ROC-AUC | 99.77% | 98.29% | 98.58% |
| Balanced accuracy | 97.60% | 55.22% | 50.00% |
| False positive rate | 4.21% | 89.45% | 100.00% |
| Phishing recall | 99.40% | 99.89% | 100.00% |

On the external sample, the candidate flagged all 63,254 URLs, including all 275 legitimate examples. Accuracy equals the all-phishing majority-class baseline. Its slightly higher ROC-AUC does not establish a usable operating threshold or calibrated score. The external sample is highly imbalanced after filtering, and source-domain exclusion does not prove source independence. Historical baseline internal results are not directly comparable with this new split.

## Follow-up

- Preserve this experiment as negative evidence; do not tune on the external diagnostic and present it as an unseen test.
- Collect a new, representative, independently sourced set with adequate legitimate and phishing domain coverage and HTTPS representation; reserve a separate untouched test set.
- Select features, model, calibration and threshold on development data only. Prefer a false-positive-sensitive criterion and report uncertainty and subgroup errors.
- Keep the currently deployed phishing model explicitly experimental; do not use it for security decisions or interpret scores as probabilities of safety.
- Do not replace release artifacts, production model schema or threshold based on this experiment.

The adjacent JSON and CSV files are the original aggregate notebook exports. The candidate and schema hashes matched the manifest in the uploaded ZIP; the serialized model is intentionally excluded from this evidence package and was not loaded during review. The model's actual execution was reported by the notebook, not independently rerun here.
