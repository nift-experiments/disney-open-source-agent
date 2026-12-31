# Disney Open Source Program Office — agent-optimised Nift migration (Round 2)

**Operation Imagineering · unofficial Nift Labs experiment · Nift v4.24.0**  
Not affiliated with, authorised by, sponsored by or endorsed by Disney Open Source Program Office or any related company or foundation.

## Pinned inputs and licences

- Upstream: https://github.com/disney/disney.github.io @ `193dd71eada02b0a80ef2cc59f21156789a5bcbf` (Next.js 15.5.x snapshot)
- Stack: Next.js / React / Octokit application
- Licences: No upstream redistribution licence; experiment tooling Apache-2.0 only. Upstream content excluded from public repos.
- See `ATTRIBUTION.md`, `upstream-provenance.json`, `LICENSE` and (for Disney) `CONTENT-NOT-PUBLISHED.md`.

## Architecture (agent-optimised)

Two static Nift templates and pre-rendered cards replace Next.js/React; a Python dependency-aware preparation stage renders catalogue cards at build time; zero npm runtime dependencies and ~3.25 KB initial JavaScript.

Pipeline: **Frozen catalogue data + authored policy/home content -> dependency-aware React/Tailwind (faithful) or Python+Nift-template (agent) -> Nift incremental publication**

Nift v4.24.0 remains the publication/dependency layer; no Nift core modifications were made. Round 1 commits and historical benchmark/verification results remain in git history and the campaign report.

## Round 2 changes

- Agent variant reaches ~0.07 s cold source-to-site publication and ~0.05 s settled no-change and ordinary page edit; metadata add/update ~0.07 s; only changed outputs are rewritten.
- Faithful variant replaces 1.8 s unconditional npm build stages with manifest-driven stage skipping: cold ~1.0 s (Tailwind dominates), no-change ~0.075 s, policy edit ~0.19 s, metadata edit ~0.075 s.
- Licensing restrictions retained: upstream policy text, hero image, React source and catalogue snapshot are excluded from public repositories.

## Verified results

- Site verification: **0 issues**; route parity 3 / 3; content mismatches None; links/anchors issues 0.
- Site negative controls: 4/4 detected; clean after restore: True.
- Round 2 incremental correctness: byte-identical A→B→A restoration, add/delete cleanup, missing-output repair, template round-trip, search/nav consistency and clean-build equivalence verified; stale cache/API/search/nav negative controls detected (see `verification/round2-tests.json` and campaign evidence).

Structured reports: `verification/verify-site.json`, `verification/verify-api.json`, `verification/negative-site.json`, `verification/round2-tests.json`; benchmarks: `benchmarks/results.json`.

## Round 2 measured performance (prepared-input workload definitions in campaign report)

- cold source to site seconds: **0.073 s (n=5; range 0.071–0.073)**
- prepared input full seconds: **0.070 s (n=5; range 0.067–0.070)**
- settled no change seconds: **0.053 s (n=10; range 0.051–0.054)**
- ordinary doc edit seconds: **0.056 s (n=5; range 0.053–0.056)**
- metadata add seconds: **0.072 s (n=5; range 0.070–0.078)**
- template edit seconds: **0.069 s (n=5; range 0.068–0.071)**

Full sample arrays and rebuilt-page counts are in `benchmarks/results.json`; all numbers are direct wall-clock measurements on the single benchmark host unless explicitly qualified. No-change invocations use Nift's incremental `nift build` (not `--all`) and rebuild exactly zero pages.

## Reproduce

```sh
# Acquire pinned upstream sources/toolchain as described in investigation/BASELINE.md
# Round 2 preparation/publish entry points:
#   Newton:   scripts/prepare2.py / scripts/publish.py
#   OpenUSD:  scripts/prepare2.py / scripts/publish.py (guide sources + normalized Doxygen API JSON)
#   Disney:   agent scripts/prepare.py + scripts/publish.py; faithful scripts/publish.mjs (npm install first)
#   Smithy4s: scripts/prepare2.py / scripts/publish.py (source/raw + validated source/mdoc cache)
#   MaterialX:scripts/prepare2.py / scripts/publish.py (website source + docs Markdown + normalized Doxygen JSON)
# Verify against freshly frozen upstream baselines; raw benchmark and correctness evidence is in benchmarks/ and verification/.
```

Generated contexts/outputs, dependencies and large upstream checkouts are intentionally omitted from this repository. Disney upstream content, policy text, hero image, React source and catalogue data are excluded from public repositories pending permission.

## Known limitations and divergences

- Round 2 targets are engineering objectives, not hard certification requirements; measured values above are reported honestly including any misses (see report for target comparison).
- Expensive upstream generators remain required for the work they uniquely own: Doxygen for C++ parsing, sbt/mdoc for executable Scala examples when their source changes, Python/Warp introspection provenance for Newton's API model, and notebook execution when code/dependencies change. Sphinx/Eleventy/Next.js runtime publication was removed.
- Newton notebooks: a cache-empty publication must execute notebooks (measured execution ~268 s on CPU-only host); valid retained outputs or code-unchanged prose edits do not execute notebooks. The retained Python/Warp API model is an authoritative validated extraction rather than a fresh Sphinx autodoc run.
- Smithy4s compiled example edits require selective mdoc refresh (external sbt/mdoc stage); stale compiled examples are rejected until refreshed.
- OpenUSD full Doxygen baseline timing predates the final +131 markdown documentation pages (+2%); full-pipeline figure is qualified. Doxygen graph/source auxiliary pages are replaced by structured links.
- Verification is exhaustive for canonical routes/content/API inventories and sampled for browser/axe accessibility; sampled checks are not full WCAG certification.
- Detailed per-project limitations are retained in `investigation/KNOWN-DIVERGENCES.md` and the campaign report.

## Licence

Experiment tooling, templates and scripts: Apache-2.0. Upstream content remains under upstream terms/notices; see `ATTRIBUTION.md`.
## Round 3 — Industrialised engineering

Round 3 keeps certified Nift v4.24.0 and focuses on dependency-aware caching, avoiding whole-corpus rewrites, and independent verification. Full current-only results and honest target misses are in [`benchmarks/round3-results.json`](benchmarks/round3-results.json).

- Changes: Explicit metadata-add artefact-update assertion added to the Round 3 correctness suite; Round 2 dependency-aware Python preparation retained (no Node in hot path).
- Prepared-input publication: **0.07 s**, target 0.06 s
- Settled no-change publication: **0.06 s**, target 0.04 s
- Ordinary guide/content edit: **0.056 s**, target 0.05 s

- Verification: site 0 issues across 3 routes; API: n/a; negative controls: 4/4 agent site controls.
- v4.25 native task-runner evaluation is blocked: the candidate is not officially published/tagged (`published: false`); headline measurements use certified v4.24.0.
- Round 1 and Round 2 history is preserved via repository tags `round1` and `round2`.
## Round 4 — Final engineering round

Round 4 repairs the published report layout/graphic/benchmark provenance, completes selective mdoc and Newton API/notebook workflows, evaluates released Nift v4.25 tasks, and records final paired measurements.

- Final paired results for this variant: `{"prepared": 0.09, "noop": 0.07, "edit": 0.08}` (full raw samples/CIs/RSS in `benchmarks/round4-results.json`).
- Round 4 paired final measurements recorded; targets remain partial/missed as documented in the report.
- v4.25.0 released and verified; task-runner evaluation evidence in `benchmarks/v425-eval-results.json` / `benchmarks/v425-release.json`.
- Round 1, Round 2 and Round 3 history preserved via tags `round1`, `round2`, `round3`.
## Round 5 — Optimisation, correctness closure and production readiness

Round 5 closes correctness gaps, implements faithful OpenUSD pre-rendering and selective Smithy link hygiene, restores OpenUSD canonical corpus coverage, evaluates production v4.25 shared-cache tasks, and publishes fresh complete cold and 10-repetition paired benchmarks.

- Final v4.25 paired medians for this variant: `{"prepared": 0.07, "noop": 0.06, "edit": 0.065}` (raw samples/CIs/RSS in `benchmarks/round5-results.json`; summary in `benchmarks/round5-summary.json`).
- Complete cold 0.041 s; prepared 0.07–0.09 s; no-op 0.06–0.09 s; edit 0.065–0.09 s.
- Round 1–4 history preserved via tags `round1`, `round2`, `round3`, `round4`.

## Round 5.1 — Final certification and closure

- Corrected benchmark harness: output HTML, Nift publication state and search index removed before every prepared-input observation; rebuilt-page counts verified for every observation; settled no-change required zero rebuilt pages; ABBA 10-repetition ordering with high-resolution monotonic timing.
- Certified v4.25.0 medians for this variant: `{"prepared": 0.0841, "noop": 0.0659, "edit": 0.0747}` (raw samples, 95% CIs, RSS and rebuilt counts in `benchmarks/round51-bench.json`).
- Round 5 mixed-state prepared-input values are withdrawn; historical evidence remains available in repository history/tags.
- Round 5.1 uses ordinary commits; tags `round1`–`round5` preserve prior revisions.

## Round 5.2 — Final housekeeping and certification integrity

- Report editorial reconciliation and strengthened consistency checker: structured `data-measurement` identifiers validate 30 paired measurements, output sizes, cold/cached IDs, canonical counts, negative controls, stale-text exclusion and architecture spacing; 6/6 checker negative controls detected.
- Benchmark harness strictness updated: no-change requires explicitly `rebuilt == 0`; Round 5.1 raw audit confirmed all no-change rebuilt counts were 0 and prepared counts matched expected pages; edit baseline-settling qualification documented.
- Newton bounded investigation: 268 s vs 370 s notebook observation attributed to CPU contention with concurrent Sphinx -j4 API extraction on the same 4-vCPU host, not a source/workload regression; deeper notebook parallelism/Warp caching remains optional specialist work. See `benchmarks/round52-investigation.json`.
- OpenUSD/Newton v4.25 external-source wrapper tasks are explicitly marked experimental; caching is not production-certified until external documentation/source inputs are declared via project-relative manifests/hash-stamps.
- Round 5.1 measurements retained with statistical/qualification notes; historical round tags preserved; normal commit only.

## Round 6 — Optimisation and measurement campaign

- OpenUSD parallel XML extraction: cold 43.36 s → 15.84 s (2.74×), byte-identical 6,620-compound canonical output; direct complete cache-empty pipeline 106.42 s → 79.65 s. Doxygen NUM_PROC_THREADS=4 attempt 42.15 → 32.54 s rejected (5 compound IDs/36 pages changed).
- Newton notebook worker architecture implemented (`--notebook-workers`, opt-in): warm Warp-cache execution 96.32 s (1 worker) → 84.14 s (2 workers); Warp kernel cache reuse 357.08 s cold → 96.32 s warm; direct complete cold pipeline with workers=2 measured 334.47 s wall (vs 380.72 s prior estimate). Notebook/Sphinx contention observed.
- Smithy4s complete cold sbt/mdoc measured 350.08 s + publication 8.19 s = 358.27 s (80 files, 0 errors); no unsafe optimisation retained.
- MaterialX complete Doxygen-to-site not measured; invalid Doxygen config attempt recorded, no value substituted.
- Round 6 evidence in `benchmarks/{results.json,optimisation-comparison.json}`; task-cache external-source safety remains an explicit limitation.

## Round 7 — Specialist pipeline optimisation, reproducibility and certification

- Actual Round 6 implementation scripts are now published in the four affected repositories (Newton `prepare2.py`/`publish.py` notebook workers; OpenUSD `doxygen_extract.py` parallel extraction and `api_build2.py`), verified from fresh `git clone` of GitHub and `py_compile`.
- MaterialX valid complete cache-empty pipeline established: faithful 6.39 s / agent 6.43 s wall (Doxygen ~1.85 s + extraction 0.53 s + publication ~4.0 s; 324 compounds / 326 XML; target <10 s met).
- Retained Round 6 specialist results: OpenUSD complete 79.65 s (parallel extraction 15.84 s vs 43.36 s); Newton complete 334.47 s; Smithy4s complete stages 358.27 s; prepared/no-op/edit Round 5.1 values retained and labelled.
- Fresh ten-variant certification, safe external-input v4.25 caching, full cache corruption/portability and some structural mutation tests remain open; report and checker updated to distinguish fresh vs retained evidence.

## Round 8 — Specialist pipeline and certification status

- OpenUSD extraction measured 8.57 s on an 8-vCPU/16 GiB host (target <10 s met; hardware-qualified; 4-vCPU 15.84 s retained). Parallel API body generation rejected after ~4.8 GB RSS amplification with 2 workers; sequential path restored (jobs=1).
- OpenUSD public repos updated with safe sequential api_build2; MaterialX public repos now include `scripts/complete_pipeline.py` (CMake-equivalent Doxygen input; 324 compounds; complete 6.43 s agent / 6.39 s faithful).
- Round 8 attempted scheduling/memory/correctness work; fresh ten-variant certification, Newton scientific numerical equivalence, safe external-input v4.25 caching, cache corruption/portability and deeper Smithy optimisation remain outstanding.
- Round 8 evidence: `benchmarks/{results.json,linode-cleanup.json}`.
