# Round 9 — engineering, certification and task caching

Compact durable execution evidence for Round 9 is in `benchmarks/round9-results.json` and `verification/round9-*.json`; campaign-wide raw evidence is in the Operation Imagineering campaign `evidence/round9/` directory.

## Round 9 changes and results
- Added safe Nift v4.25 task configuration with project-local cache schema declaration; task cache corruption is detected (`nift cache verify`), restore falls back to clean execution (`cache-corrupt`), and cached artifact restoration reproduces outputs.
- Fresh publication 3 routes, 0 site verification issues, negative controls 3/3 (faithful) and 4/4 (agent); incremental/mutation suite 7/7; task cache corruption recovery and cross-machine cache restoration verified.

## Task runner (Nift v4.25.0)
`stage-external-inputs` (where required) runs uncached and content-hashes every external source tree, toolchain identity and environment value into `.task-inputs.json`, which is a declared input of the cached `publish` task. External edits with preserved mtimes therefore invalidate publication; reverting restores the prior cache hit. Cache schema version is recorded in `verification/task-cache-schema.json`. Where no external inputs exist, local authored sources, scripts, templates, schema file and toolchains are declared directly.

Tested: clean execution, unchanged up-to-date, deleted-output restoration, local-state loss restoration, preserved-mtime input change and revert, corrupt cache object detection (`cache verify` fails) with `cache-corrupt` fallback execution and correct output, relocated worktree cache reuse, and (for selected small variants) cross-machine restoration on a second Linux host with matching toolchain identity. Cache stores remain local under `.nift/task-cache/`; no external mutable deployment state is cached.
