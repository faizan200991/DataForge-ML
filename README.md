# DataForge ML

**From raw data to deployable intelligence.**

Reproducible tabular classification benchmarks, data validation, exploratory analysis, model comparison and a local REST inference API.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![FastAPI](https://img.shields.io/badge/API-FastAPI-009688) ![Status](https://img.shields.io/badge/status-early%20development-orange)

> Benchmark results are now available from the completed Colab run. The static Benchmark Studio is included; a hosted Prediction Lab is included. Model binaries are distributed separately; hosted inference deployment instructions are available; custom CSV training is not published.

[Explore Benchmark Studio online](https://faizan200991.github.io/DataForge-ML/) · [Live Prediction Lab](https://dataforge-ml-1zk4.onrender.com/studio/predict.html) · [API documentation](https://dataforge-ml-1zk4.onrender.com/docs) · [Model release](https://github.com/faizan200991/DataForge-ML/releases/tag/v0.2.0) · [Local setup](#local-api) · [Raw benchmark results](docs/benchmarks/) · [Dataset provenance](datasets/README.md)

Open `docs/index.html` in your browser for an interactive, offline dashboard. No npm install required. For GitHub Pages, publish from `main` → `/docs`.

## What works in this starter
- Four UCI dataset adapters with documented feature exclusions and domain-disjoint phishing validation.
- Six classification candidates including a dummy baseline; preprocessing fitted inside cross-validation; selection by average precision.
- Training-only EDA, held-out winner metrics, ROC/PR plots, confusion matrix and permutation importance.
- Local FastAPI inference after installing trusted model artifacts. No network access to submitted URLs.

## Pipeline
```mermaid
flowchart LR
 A[UCI datasets] --> B[Validate and split]
 B --> C[Training EDA]
 B --> D[Training CV and tuning]
 D --> E[Select model]
 E --> F[Held-out evaluation]
 F --> G[Report and model export]
 G --> H[Local REST inference]
 G --> I[Benchmark Studio]
```

## Run in Google Colab
Run the notebooks in order. Notebook 01 asks for the starter ZIP and installs code into `MyDrive/DataForgeML`; subsequent notebooks reuse that same workspace. Keep the original ZIP; do not upload private datasets. See [notebooks](notebooks/README.md).

| Notebook | Task |
|---|---|
| [01](notebooks/01_data_preparation.ipynb) | Download, clean, audit and split |
| [02](notebooks/02_eda.ipynb) | Training-only EDA and visualization |
| [03](notebooks/03_model_training.ipynb) | Cross-validation, tuning and model selection |
| [04](notebooks/04_evaluate_export.ipynb) | Held-out evaluation, explanations and ZIP exports |

## Run locally
Python 3.11 or 3.12 recommended. From repository root:
```sh
python -m venv .venv
# Windows CMD: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m dataforge_ml.workflow prepare
python -m dataforge_ml.workflow eda
python -m dataforge_ml.workflow train
python -m dataforge_ml.workflow export
```
Use `--datasets shoppers` on every stage for a smaller smoke run. `--phishing-cap 0` in the prepare stage uses all source phishing rows; default is 60,000 sampled before cleaning. Training uses a small grid; `--no-tune` is available for a smoke run. Export produces two ZIPs: report-only and model artifacts. Do not commit raw data or binaries.

## Benchmarks — Colab export (1 January 2027)

**111,281 cleaned rows · 24 model–dataset combinations · 22,904 held-out rows · 36 figures**

| Dataset | Selected model | Clean rows | Test accuracy | F1 | ROC-AUC | Average precision |
|---|---|---:|---:|---:|---:|---:|
| [PhiUSIIL phishing](docs/benchmarks/phishing/test_metrics.json) | Extra Trees | 59,978 | 98.51% | 98.33% | 99.74% | 99.82% |
| [Online shoppers](docs/benchmarks/shoppers/test_metrics.json) | Histogram Gradient Boosting | 12,205 | 68.87% | 42.60% | 78.63% | 36.61% |
| [AI4I maintenance](docs/benchmarks/maintenance/test_metrics.json) | Histogram Gradient Boosting | 10,000 | 97.90% | 71.62% | 96.91% | 83.29% |
| [Credit default](docs/benchmarks/credit/test_metrics.json) | Histogram Gradient Boosting | 29,098 | 77.35% | 53.30% | 77.53% | 54.59% |

Selection: three-fold training cross-validation by average precision (excluding dummy baseline); test results are for selected models only. Threshold 0.5. The phishing split is domain-grouped and uses a 60,000-row source sample. Other splits are stratified. See [complete outputs](docs/benchmarks/) and [environment](docs/benchmarks/environment.json).

### Benchmark visualizations

| Phishing ROC | Maintenance precision–recall |
|---|---|
| ![Phishing ROC](docs/benchmarks/phishing/roc.png) | ![Maintenance PR](docs/benchmarks/maintenance/precision_recall.png) |
| **Shoppers confusion matrix** | **Credit model comparison (training CV)** |
| ![Shoppers confusion matrix](docs/benchmarks/shoppers/confusion_matrix.png) | ![Credit model comparison](docs/benchmarks/credit/model_comparison.png) |

### Limitations

- Phishing: HTTPS dominates permutation importance. This may reflect source-specific collection patterns; independent temporal/external evaluation is required. A low score does not establish safety; a legitimate portfolio URL was flagged in a manual check.
- Shoppers: test accuracy (68.87%) is below the always-negative baseline (84.35%), but average precision is 36.61% versus 15.65% no-skill baseline. Threshold tradeoffs matter.
- Maintenance: synthetic dataset, only 68 positive held-out examples. Not validated for operational safety.
- Credit: historical data; demographic fields excluded, but fairness has not been established. Not intended for lending decisions.
- All four exceed their no-skill average-precision baselines. Scores are not necessarily calibrated; no independent reproduction or external validation has been performed.

See [data provenance and limitations](datasets/README.md). Raw datasets and model binaries are not included in this update.

## Local API
Extract `dataforge-models.zip` into `models/` (each dataset folder must contain its pipeline and schema). Match dependency versions in the exported environment manifest. Run:
```sh
python -m uvicorn dataforge_ml.api:app --host 127.0.0.1 --port 8000
```
Open `http://127.0.0.1:8000/studio/predict.html` for the local Prediction Lab, or `http://127.0.0.1:8000/docs` for interactive API documentation. Before serving, run `python scripts/smoke_inference.py` to check all four trusted pipelines. The pinned environment supports Python 3.13, matching the export; Python 3.14 is not supported by these pins. `GET /models`, `GET /models/{key}/schema`, `GET /models/{key}/metrics`, `POST /models/{key}/predict`, `POST /models/{key}/predict/batch` (up to 100 rows), and `POST /phishing/predict-url` are supported. Never load untrusted serialized models. Local startup binds to localhost; the hosted educational demo is public.

## Python SDK and CLI

Install the lightweight client from this repository (no ML dependencies needed):

```sh
python -m pip install ./sdk
dataforge-ml ready
dataforge-ml models
```

```python
from dataforge_ml_client import DataForgeClient
client = DataForgeClient()
print(client.predict_url("https://example.com"))
```

Supports model discovery, schemas, benchmark metrics, single and batch predictions, and local or hosted API connections. See [SDK documentation](sdk/README.md) and [publishing guide](sdk/PUBLISHING.md). The planned PyPI name is `dataforge-ml-client`; publication is not implied by this commit.

## Contribute
See [CONTRIBUTING](CONTRIBUTING.md), [security](SECURITY.md) and the issue tracker. Available: static Benchmark Studio. Available: Prediction Lab and bounded batch inference. Docker deployment is available as a preview; see [deployment instructions](DEPLOYMENT.md). Planned: model cards, further validation, optional React migration and additional dataset adapters. The code is MIT; datasets have their own attribution requirements.

## Public inference preview

[Open Prediction Lab](https://dataforge-ml-1zk4.onrender.com/studio/predict.html). Select single prediction or CSV batch mode, download the matching sample template, upload 1–100 synthetic rows (maximum 128 KiB), and export predictions as CSV. URL batch inference uses `POST /phishing/predict-url/batch`. Do not submit private or real credit data. Hosted free service can sleep; the first request may be slower.

See [DEPLOYMENT.md](DEPLOYMENT.md) for the Docker-based Render setup and verified release artifact installation. The static dashboard remains available separately.
