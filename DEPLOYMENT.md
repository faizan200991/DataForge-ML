# Public inference preview on Render

The GitHub Pages benchmark studio is static. The Docker service hosts the same studio and the actual Python inference API under one HTTPS origin. No CORS setup, database, GPU, or API key is needed for the demo. Do not send personal data or use predictions for real decisions.

1. Publish the exact `dataforge-models.zip` from the Colab export as the asset on GitHub release `v0.2.0`. The Docker build downloads this fixed public asset and verifies the archive and all file digests before loading it. Never load untrusted joblib files.
2. Push this deployment update to `main`.
3. In https://dashboard.render.com/ create a **Web Service** from your GitHub repository. Choose Docker, root directory blank, branch main, Free instance, health check `/ready`. The Dockerfile installs dependencies, fetches the release and runs inference smoke tests before startup.
4. After deployment, copy the actual HTTPS origin from Render. Test `/ready`, `/docs`, and `/studio/predict.html`. Run all four examples. Check the service memory and logs; the free instance has resource and sleep limits.
5. Run `python scripts/set_hosted_url.py https://YOUR-SERVICE.onrender.com` with the actual origin. Commit `docs/hosted-config.js` and push to main. The Pages Prediction Lab then links visitors to the public hosted lab.

The hosted demo is intentionally limited: one process, bounded request bodies, up to 100 batch rows, and a concurrency limit. There is no authentication or per-user rate limiting yet. Review dependency security, add rate limiting, and validate the models independently before considering a production deployment. The free service may sleep or run out of memory; no availability guarantee.
