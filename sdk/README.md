# DataForge ML Client

A lightweight, dependency-free Python SDK and CLI for the DataForge ML educational benchmark inference API. Use a hosted or self-hosted server; the SDK itself does not train models or execute inference offline.

[Benchmark Studio](https://faizan200991.github.io/DataForge-ML/) · [Prediction Lab](https://dataforge-ml-1zk4.onrender.com/studio/predict.html) · [REST API](https://dataforge-ml-1zk4.onrender.com/docs) · [Source](https://github.com/faizan200991/DataForge-ML)

## Install from PyPI

Python 3.10 or newer.

```sh
python -m pip install dataforge-ml-client
```

[PyPI project](https://pypi.org/project/dataforge-ml-client/). For development, install from the repository root:

```sh
python -m pip install ./sdk
```

The published PyPI distribution is `dataforge-ml-client`. Do not install the unrelated `dataforge-ml` distribution.

## Python quickstart

```python
from dataforge_ml_client import DataForgeClient

client = DataForgeClient()
print(client.ready())
print(client.models())
print(client.predict_url("https://example.com"))
print(client.predict_urls(["https://example.com", "https://example.org"]))

features = {
    "type": "L", "air_temperature": 300, "process_temperature": 310,
    "rotational_speed": 1500, "torque": 40, "tool_wear": 100,
}
print(client.predict("maintenance", features))
print(client.predict_batch("maintenance", [features, {**features, "tool_wear": 150}]))
```

`schema(model)` returns the expected feature names and types; `metrics(model)` retrieves held-out benchmark results. Model keys: `phishing`, `shoppers`, `maintenance`, `credit`. Batch requests accept 1–100 rows and up to 256 KiB of JSON. Use URL-specific methods for raw URLs. Errors raise `DataForgeError` (with an HTTP status when available) or `ValueError` for invalid local arguments. Requests time out by default after 90 seconds; a sleeping free hosting instance may need a retry by the caller.

For self-hosting, use `DataForgeClient("http://127.0.0.1:8000")` with the repository's FastAPI server and trusted model artifacts. Non-local origins require HTTPS.

If the CLI is missing or the first request times out, see [Windows setup and API troubleshooting](https://github.com/faizan200991/DataForge-ML/blob/main/DEPLOYMENT.md#troubleshooting).

## CLI

```sh
dataforge-ml --help
dataforge-ml ready
dataforge-ml models
dataforge-ml schema maintenance
dataforge-ml metrics phishing
dataforge-ml url https://example.com
```

`predict MODEL FILE` accepts a JSON object of feature values; `batch MODEL FILE` accepts a JSON array of such objects; `urls FILE` accepts a JSON array of strings. Successful commands emit JSON to stdout. Errors emit a message to stderr with a nonzero exit code. `python -m dataforge_ml_client` works as an alternative to the CLI executable. The `--base-url` and `--timeout` global options must precede the subcommand.

## Limitations and privacy

The SDK sends inputs to the configured API. Use synthetic inputs only, never private credit data, personal data or secret URLs. Model scores are not necessarily calibrated. The phishing model has known false positives, and the maintenance benchmark uses synthetic data. Do not use this educational demo for security, industrial safety or lending decisions. See the main repository for benchmark provenance and limitations. No uptime or production reliability guarantees.

MIT license. The client is independently packaged from the heavier training toolkit.
