# Phishing V2 and release gate checks

The notebook is experimental. It compares six configurations without using the UCI holdout or previously inspected LegitPhish diagnostic for selection. It exports the candidate and its threshold separately. Do not replace the existing published model or manifest; the API still assumes a threshold of 0.5. A fresh external test with sufficient legitimate domains and a separate promotion decision are required. The original and new internal test splits differ; do not present their results as a paired comparison. Do not commit raw URLs, Drive data, or experimental model files.

## Colab

Open `notebooks/05_phishing_v2.ipynb` in Colab, use a CPU runtime (Python 3.12 or 3.13 if available), then Run all. Upload your previously used `url_features_extracted1.csv` when prompted, or place it at `MyDrive/DataForgeML/url_features_extracted1.csv`. The notebook validates the CSV and baseline hashes. Output: `MyDrive/DataForgeML/phishing-v2/dataforge-phishing-v2-results.zip`. A runtime restart may be necessary after installing pinned versions. No live dataset URL is visited.

## Linux audit

Run `Linux runtime audit` manually on main. It builds the actual Dockerfile, which verifies and smoke-tests the trusted release artifacts, and audits the installed Python inventory from the image. It also runs a bounded local HTTP check with one CPU and 512 MB. Download the workflow artifact for its JSON reports. This does not audit OS packages, the exact live Render image, sustained public load, or the development Pillow dependency. A passing workflow is not a claim of complete security.

## Release gates

- [ ] Review V2 experiment and preserve prior model results.
- [ ] Complete fresh representative external validation before any candidate promotion; if insufficient, keep the old model clearly marked experimental or disable its public verdicts.
- [ ] Verify Linux image audit and bounded local HTTP checks; review public abuse controls separately.
- [ ] Document remaining development advisories and upgrade when a fix is available.
- [ ] Upload social preview, polish README after technical review, and verify CI and Render deployed commit.
- [ ] Publish official educational release only after reviewing the above; retain previous artifact release. No automatic PyPI publish.
