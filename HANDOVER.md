# HANDOVER — Disney Open Source Program Office (agent)

State: migration implemented, built, verified and benchmarked for Operation Imagineering (Nift v4.24.0). See `README.md` for key numbers and `verification/` for raw reports.

- Upstream pinned revision: `193dd71eada02b0a80ef2cc59f21156789a5bcbf` (Next.js 15.5.x snapshot).
- Rebuild locally: acquire pinned upstream sources/toolchain as described in `investigation/BASELINE.md`, run `scripts/prepare.py` with local paths, then `nift build --all`.
- Do not commit generated contexts, outputs, dependency trees or upstream restricted content (Disney).
- Verification: rerun `verification/verify_sites.py`/`verify_api.py` against a freshly frozen upstream baseline; negative controls are reproducible with `verification/site_negative_controls.py`.
- Host evidence was collected on a single inexpensive CPU-only Linode and deleted after collection; raw benchmark JSON is committed in `benchmarks/results.json`.
- Remaining work / deferred items: see `investigation/KNOWN-DIVERGENCES.md` and limitations in `README.md`. No Nift core changes were requested.
