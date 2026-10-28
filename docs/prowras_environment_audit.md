# ProWRAS environment audit

Date: 2026-10-28.

The project virtual environment now has `metric-learn==0.7.0` and
`smote-variants==1.0.1`; `pip check` reports no broken requirements.

`import smote_variants` succeeds. The installed 1.0.1 API exposes `ProWSyn`,
`Random_SMOTE`, and `SYMPROD`, but does not expose a `ProWRAS` class. Therefore
the requested Table 12 sampler remains unavailable in the pinned package, even
after resolving the prior missing `metric-learn` dependency. `ProWSyn` is not
used as a substitute for ProWRAS.

The prior full dependency installation attempt was interrupted while fetching
optional TensorFlow/MKL components. The final installation uses the pinned
wheel with `--no-deps`; all dependencies needed for import are present.
