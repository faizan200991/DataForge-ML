# Models
Four exported pipelines are available in the separately supplied `dataforge-models.zip`. Extract that ZIP directly into this directory. The ZIP is not committed to Git. See `manifest.json` for its SHA-256, expected class order, and dependency versions. Before `/ready` reports success, the API verifies each pipeline and schema digest, then checks the feature schema and fitted class order. Only load your own trusted joblib files. A checksum verifies consistency, not safety.

Run `python scripts/smoke_inference.py` from the repository root with the pinned environment. Models are educational, not validated for security, lending, or industrial safety decisions.
