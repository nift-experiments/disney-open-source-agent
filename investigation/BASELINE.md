# Baseline

- Upstream project: Disney Open Source Program Office
- Upstream repo/commit: https://github.com/disney/disney.github.io @ `193dd71eada02b0a80ef2cc59f21156789a5bcbf`
- Version: Next.js 15.5.x snapshot
- Upstream architecture: Next.js / React / Octokit application
- Complete upstream pipeline: Frozen GitHub catalogue data -> React SSR/client bundle + Tailwind (faithful) or Nift templates + vanilla JS (agent) -> Nift publication
- Licences: No upstream redistribution licence; experiment tooling Apache-2.0 only
- Verification: see `../verification/` and `../benchmarks/results.json`.
- Baseline was frozen as source revision + lockfiles/tool versions + measured build commands; generated upstream output is kept on the benchmark host only and summarised in `README.md` and evidence files.
