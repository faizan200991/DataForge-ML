# Publishing the client SDK

## Build and verify release artifacts

The manually triggered [Release artifacts workflow](../.github/workflows/release-artifacts.yml) builds the SDK distribution, creates a CycloneDX SBOM for the installed wheel environment, and bundles both with a `SHA256SUMS` manifest as a downloadable Actions artifact. It requires no publishing credentials and does not publish to PyPI or create a GitHub release.

After downloading and extracting the complete artifact, verify its files from that directory:

```bash
sha256sum --check SHA256SUMS
```

On macOS, use `shasum -a 256 -c SHA256SUMS`. The manifest covers the wheel, source archive, and SBOM; it does not checksum itself. The SBOM is JSON in CycloneDX 1.6 format and describes the Python environment used to install the wheel.

## Publish to PyPI

1. Build and test locally: `python -m pip install build twine`, `python -m build sdk --outdir sdk/dist`, `python -m twine check sdk/dist/*`, `python -m pip install ./sdk`, `python -m unittest discover -s sdk/tests -v`.
2. Push SDK code and workflows to main; check SDK checks in GitHub Actions.
3. Register or sign in at https://pypi.org/ and configure 2FA. Open https://pypi.org/manage/account/publishing/ and add a pending GitHub trusted publisher. Name: `dataforge-ml-client`; owner: `faizan200991`; repository: `DataForge-ML`; workflow: `publish-sdk.yml`; environment: `pypi`. The proposed name is not reserved until publication and PyPI must accept it. If rejected, choose a different distribution name and update metadata/docs before publishing.
4. Configure the repository's `pypi` environment to allow only the main branch. The workflow is manually triggered, not automatic on push.
5. Run `gh workflow run publish-sdk.yml --ref main` and inspect the run. It builds and checks artifacts in one job, then publishes in a separate OIDC-authorized job. No long-lived PyPI token is required.
6. After a successful publish, verify the PyPI page and install in a clean environment: `python -m pip install dataforge-ml-client==0.3.0`. Check `dataforge-ml --version`, `dataforge-ml ready`, and `dataforge-ml url https://example.com`.
7. PyPI distribution versions cannot be overwritten. Bump version metadata and package version together for future releases. Keep the backend's model release v0.2.0 unchanged; Docker retrieves its artifacts from that release.

Official guide: https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/
