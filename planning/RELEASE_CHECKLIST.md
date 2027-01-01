# DataForge ML — v1.0.0 educational release checklist

## Evidence recorded before tagging

- [x] Original benchmark exports, four frozen model artifacts and reproducible notebooks published.
- [x] Original external phishing evaluation and V2 diagnostic documented; V2 not promoted.
- [x] Four individual model cards and explicit educational-use warnings published.
- [x] Verified archive installation (22 files); 31 core tests, 13 SDK tests, eight CSV assertions and four local inference pipelines passed before the final community-documentation update.
- [x] Linux runtime audit and 13 HTTP checks passed at commit `15e4983` ([run](https://github.com/faizan200991/DataForge-ML/actions/runs/53082041833)); 37 audited packages had no known vulnerability entries.
- [x] Published SDK installed from PyPI and public API integration examples executed.
- [x] GitHub Pages, Render deployment, social preview and README redesign completed.
- [x] Original issues #2, #6, #10 and #11 closed; contributed PRs #49 and #50 merged. Review other issues individually rather than closing unfinished work.

## Final release gates

- [ ] Enable or verify private vulnerability reporting and inspect community documentation.
- [ ] Push final documentation and confirm CI and Pages checks on the new release commit. Confirm the final README and release notes accurately describe limitations.
- [ ] Confirm the intended tag target is the full SHA of the verified final commit on `main`.
- [ ] Publish v1.0.0 with `planning/RELEASE_NOTES_DRAFT.md`; verify release page and public endpoints.

## Future work (not claimed complete)

Representative independent phishing validation and improved models, public API authentication/quotas, sustained capacity testing, accessibility improvements, training dependency remediation and additional dataset adapters remain future work. Review open issue acceptance criteria before closing any task. No production reliability or model safety claim is made.

See [security review](SECURITY_REVIEW.md), [model cards](../model-cards/README.md), [external evaluation](../validation/README.md) and [V2 results](../validation/phishing-v2/README.md).
