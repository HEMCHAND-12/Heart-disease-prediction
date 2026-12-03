# Sampler capability audit — 2026-12-03

Preliminary capability inspection only; Phase 2 is not complete. The main `.venv` was not modified.

Command executed:

```bash
MPLCONFIGDIR=/tmp/parsel-mpl .venv-samplers/bin/python - <<'PY'
import importlib.metadata as metadata
import smote_variants as sv
print(metadata.version('smote-variants'))
for name in ('ProWRAS', 'ProWSyn', 'LoRAS', 'MWMOTE', 'RWOS', 'RWO_sampling'):
    print(name, getattr(sv, name, None))
PY
```

Installed smote-variants: **1.0.1**. Import succeeds.

| Requested method | Export found | Finding |
|---|---|---|
| ProWRAS | none | `ProWSyn` exists but is a different method, never a substitute |
| LoRAS | none | No `LoRAS` attribute |
| MWMOTE | `smote_variants.oversampling._mwmote.MWMOTE` | Reference package implementation exists; no reimplementation needed yet |
| RWOS | `smote_variants.oversampling._rwo_sampling.RWO_sampling` | Export exists under a different class name; requires semantic check against original method |

No older pinned package versions have been installed or inspected in this run. No sampler reimplementation has been written or evaluated. No reference-versus-reimplementation comparison has been run. Import availability does not establish algorithm equivalence or successful resampling.

The locally supplied Noor paper was extracted with `pdftotext -layout`. Algorithms 1, 2, 6, and 8 give only short outlines; original method descriptions must be consulted before claiming faithful reimplementations. In particular Algorithm 1 does not specify all cluster or shadow-sampling hyperparameters. Document implementation choices and label new code “re-implementation, not reference code”.

## Completed code-only follow-up

The initial capability findings above are retained as history. `scripts/audit_sampler_releases.py` subsequently inspected and SHA-256-verified archives for all 52 published smote-variants releases returned by PyPI; there were no archive-read errors. No `ProWRAS` or `LoRAS` class declarations were found. `MWMOTE` and `RWO_sampling` are present in the installed 1.0.1 source and cite the corresponding original methods. Static absence is bounded to inspected archives and exact class names; it is not an installation test of every historical dependency stack.

Reproduce the archive audit without modifying an environment:

```bash
.venv/bin/python scripts/audit_sampler_releases.py --output /tmp/sampler_release_audit.json
```

Full release names, source URLs, hashes and class locations are in [sampler_release_audit.json](sampler_release_audit.json). The source-backed ProWRAS and LoRAS project implementations are explicitly named `ProWRAS_reimplementation` and `LoRAS_reimplementation`, labelled **re-implementation, not reference code**. MWMOTE and RWO_sampling retain their existing package implementations behind explicit adapters, so redundant reimplementations were not introduced. All four methods have synthetic class-count, training-only pipeline and seed-determinism tests. Author-code numerical equivalence for the two new samplers has not been established; see [component_implementations.md](component_implementations.md) for primary sources, defaults and deviations. No new sampler performance results were generated.
