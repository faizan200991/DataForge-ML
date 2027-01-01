# Dataset adapters

Dataset preparation uses the `DatasetAdapter` contract in `dataforge_ml/data.py`.
An adapter declares its source and target, cleans a raw `DataFrame` into
`(features, labels, optional_groups)`, and returns train/test row indices from
the cleaned data. Group-aware datasets can use the groups argument when splitting;
the maintenance adapter demonstrates ordinary stratified splitting.

To add an adapter:

1. Implement `source`, `target`, `clean(raw)`, and `split(X, y, groups)`.
2. Register the adapter in `ADAPTERS` and add its provenance and target metadata
   to `SPECS`. Keep raw dataset files out of the repository.
3. Add a small synthetic pytest fixture that verifies feature exclusions,
   labels, and deterministic split behavior without downloading data.
4. Run `python -m pytest -q tests/test_dataset_adapters.py` and
   `python -m pytest -q`.

The existing `prepare(key, raw)` function remains available to callers. Dataset
acquisition in `fetch_and_split` still uses UCI IDs from `SPECS`; tests should
mock that boundary and exercise adapter cleaning/splitting with local fixture
data. Follow the [dataset provenance and responsible-use notes](../datasets/README.md)
when recording a new source.
