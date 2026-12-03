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
