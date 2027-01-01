# Public inference preview on Render

The GitHub Pages benchmark studio is static. The Docker service hosts the same studio and the actual Python inference API under one HTTPS origin. No CORS setup, database, GPU, or API key is needed for the demo. Do not send personal data or use predictions for real decisions.

1. Publish the exact `dataforge-models.zip` from the Colab export as the asset on GitHub release `v0.2.0`. The Docker build downloads this fixed public asset and verifies the archive and all file digests before loading it. Never load untrusted joblib files.
2. Push this deployment update to `main`.
3. In https://dashboard.render.com/ create a **Web Service** from your GitHub repository. Choose Docker, root directory blank, branch main, Free instance, health check `/ready`. The Dockerfile installs dependencies, fetches the release and runs inference smoke tests before startup.
4. After deployment, copy the actual HTTPS origin from Render. Test `/ready`, `/docs`, and `/studio/predict.html`. Run all four examples. Check the service memory and logs; the free instance has resource and sleep limits.
5. Run `python scripts/set_hosted_url.py https://YOUR-SERVICE.onrender.com` with the actual origin. Commit `docs/hosted-config.js` and push to main. The Pages Prediction Lab then links visitors to the public hosted lab.

The hosted demo is intentionally limited: one process, bounded request bodies, up to 100 batch rows, and a concurrency limit. There is no authentication or per-user rate limiting yet. Review dependency security, add rate limiting, and validate the models independently before considering a production deployment. The free service may sleep or run out of memory; no availability guarantee.

## Troubleshooting

### Which Python is running on Windows?

For the [remote client](sdk/README.md#install-from-pypi), use Python 3.10 or newer. For [local inference](README.md#reproduce-and-self-host), use Python 3.13 in a separate, fresh environment to match the released models.

In **Command Prompt**, start in a folder without an existing `.venv` (the repository root for local inference). Check the version first. If it is wrong, select the intended interpreter before creating the environment.

```bat
python --version
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip --version
```

The pip location should be under `.venv\Lib\site-packages`. Continue with the installation instructions for your chosen path above.

- **If PowerShell blocks activation**, skip activation and call the environment's interpreter directly. Run `.\.venv\Scripts\python.exe -m pip --version` to check it. Use that same executable in place of `python` for installation and subsequent commands.
- **If pip warns that the scripts directory is outside PATH** or the CLI is missing, check the pip location again. Install `dataforge-ml-client` in that environment. Its command is `dataforge-ml`, which is also the name of an unrelated package on PyPI.
- **If a model version warning appears**, check the Python version and the versions pinned in [requirements-runtime.txt](requirements-runtime.txt). Recreate the serving environment with those dependencies. Only load trusted artifacts from the pinned release.

### The dashboard opens but the API does not respond

GitHub Pages serves static files even when the API is asleep. The SDK base URL is the service origin, such as `https://dataforge-ml-1zk4.onrender.com` or `http://127.0.0.1:8000` for a local server. Leave out paths such as `/docs`, `/studio/` and `/ready`. Use HTTPS for remote hosts and keep credentials out of URLs.

Open [health](https://dataforge-ml-1zk4.onrender.com/health) and then [readiness](https://dataforge-ml-1zk4.onrender.com/ready) in a browser. For your own deployment, use the same paths on your API origin. Neither check needs prediction data.

| What you see | What to check next |
|---|---|
| The first request times out after inactivity | A free instance may be waking up. Wait and retry the health check once. A timeout alone cannot confirm a cold start. If it persists, check the origin and service logs. |
| HTML or a 404 at either path | Check that you are calling the API host and that the path appears only once. |
| `/health` returns `{"status":"ok"}` | The API responds. Check `/ready` to see whether it can load the models. |
| `/ready` returns 503 with `Model artifacts missing or incompatible` | Check the service's model directory, manifest and runtime versions. Follow the [verified model setup](README.md#reproduce-and-self-host) before retrying. Do not bypass checksum checks. |
| `/ready` returns `status` of `ready` and a model count | The models loaded. If only the SDK fails, compare its configured base URL with the working origin. |
