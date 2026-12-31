# Data sources
Downloaded by notebook 01 via `ucimlrepo`. No raw data committed. All listed UCI dataset pages identify CC BY 4.0; retain attribution and describe transformations. Code MIT does not replace data licensing.

| Benchmark | Source | Notes |
|---|---|---|
| Phishing | [Prasad & Chandra, PhiUSIIL](https://archive.ics.uci.edu/dataset/967/phiusil-phishing-url-dataset) | 235,795 source URLs; default stratified sample 60,000 before cleaning; URL-only local lexical features; phishing mapped to 1; domain group holdout/CV; no live URLs exported. |
| Shoppers | [Sakar & Kastro](https://doi.org/10.24432/C5F88Q) | 12,330 sessions; PageValues removed; session-level retrospective benchmark, not early-session inference. |
| Maintenance | [Matzka, AI4I](https://doi.org/10.24432/C5HS5C) | 10,000 synthetic rows; remove IDs and all five failure-mode labels. Not a prospective industrial validation. |
| Credit | [Yeh](https://doi.org/10.24432/C55S3H) | 30,000 Taiwan records; direct demographic attributes excluded; no fairness or lending-readiness claim. |
