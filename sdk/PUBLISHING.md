# Publishing the client SDK

1. Build and test locally: `python -m pip install build twine`, `python -m build sdk --outdir sdk/dist`, `python -m twine check sdk/dist/*`, `python -m pip install ./sdk`, `python -m unittest discover -s sdk/tests -v`.
2. Push SDK code and workflows to main; check SDK checks in GitHub Actions.
3. Register or sign in at https://pypi.org/ and configure 2FA. Open https://pypi.org/manage/account/publishing/ and add a pending GitHub trusted publisher. Name: `dataforge-ml-client`; owner: `faizan200991`; repository: `DataForge-ML`; workflow: `publish-sdk.yml`; environment: `pypi`. The proposed name is not reserved until publication and PyPI must accept it. If rejected, choose a different distribution name and update metadata/docs before publishing.
4. Configure the repository's `pypi` environment to allow only the main branch. The workflow is manually triggered, not automatic on push.
5. Run `gh workflow run publish-sdk.yml --ref main` and inspect the run. It builds and checks artifacts in one job, then publishes in a separate OIDC-authorized job. No long-lived PyPI token is required.
6. After a successful publish, verify the PyPI page and install in a clean environment: `python -m pip install dataforge-ml-client==0.3.0`. Check `dataforge-ml --version`, `dataforge-ml ready`, and `dataforge-ml url https://example.com`.
7. PyPI distribution versions cannot be overwritten. Bump version metadata and package version together for future releases. Keep the backend's model release v0.2.0 unchanged; Docker retrieves its artifacts from that release.

Official guide: https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/
