# DataForge ML

**From raw data to deployable intelligence.**

Reproducible tabular classification benchmarks, data validation, exploratory analysis, model comparison and a local REST inference API.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![FastAPI](https://img.shields.io/badge/API-FastAPI-009688) ![Status](https://img.shields.io/badge/status-early%20development-orange)

> Early development: real benchmark results and pretrained models have not yet been published. Dashboard and custom CSV training are planned, not shipped.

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
 G -. planned .-> I[Dashboard]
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

## Benchmarks
| Dataset | Source rows | Result |
|---|---:|---|
| PhiUSIIL phishing | 235,795 | Pending |
| Online shoppers | 12,330 | Pending |
| AI4I maintenance | 10,000 | Pending |
| Credit default | 30,000 | Pending |

See [data provenance and limitations](datasets/README.md). Results will be added after reproducible execution. Model scores are not guarantees or calibrated probabilities. Financial and industrial examples are educational only.

## Local API
Extract `dataforge-models.zip` into `models/` (each dataset folder must contain its pipeline and schema). Match dependency versions in the exported environment manifest. Run:
```sh
python -m uvicorn dataforge_ml.api:app --host 127.0.0.1 --port 8000
```
Open `http://127.0.0.1:8000/docs` for interactive API documentation. `GET /models`, `GET /models/{key}/schema`, `GET /models/{key}/metrics`, `POST /models/{key}/predict`, and `POST /phishing/predict-url` are supported. Never load untrusted serialized models. API is local-only by default.

## Contribute
See [CONTRIBUTING](CONTRIBUTING.md), [security](SECURITY.md) and the issue tracker. Planned: React dashboard, batch inference, model cards, Docker, additional dataset adapters. The code is MIT; datasets have their own attribution requirements.
