# Models
Four exported pipelines are available in the separately supplied `dataforge-models.zip`. Extract that ZIP directly into this directory. The ZIP is not committed to Git. See `manifest.json` for its SHA-256 and dependency versions. Only load your own trusted joblib files. A checksum verifies consistency, not safety.

Run `python scripts/smoke_inference.py` from the repository root with the pinned environment. Models are educational, not validated for security, lending, or industrial safety decisions.
