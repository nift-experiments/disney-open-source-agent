# Attribution and licence

This is an unofficial Nift Labs experimental migration created for Operation Imagineering. It is not affiliated with, authorised by, sponsored by or endorsed by Disney Open Source Program Office or any related company or foundation.

## Upstream project

- Repository: https://github.com/disney/disney.github.io
- Pinned revision: `193dd71eada02b0a80ef2cc59f21156789a5bcbf`
- Documentation/release: Next.js 15.5.x snapshot
- Stack: Next.js / React / Octokit application
- Pipeline: Frozen GitHub catalogue data -> React SSR/client bundle + Tailwind (faithful) or Nift templates + vanilla JS (agent) -> Nift publication
- Licence summary: No upstream redistribution licence; experiment tooling Apache-2.0 only

## Source and content notices

- Source: Next.js 15 / React 18 / Octokit site @ commit 193dd71eada02b0a80ef2cc59f21156789a5bcbf
- Licence: no open-source licence stated; README states Copyright The Walt Disney Company, all rights reserved.
- Upstream page text, policy text, hero image and GitHub catalogue are NOT redistributed in the published experiment repository; only independently authored migration tooling, templates, measurements and reproducibility instructions are published.

## Experiment material

Original migration preparation scripts, Nift templates, client CSS/JS, verification harnesses and benchmark tooling are licensed under Apache-2.0 (`LICENSE`). Upstream documentation, code comments, images, logos and generated API text remain the work of their respective authors and are reproduced only where upstream licensing permits. Where redistribution rights are unclear, upstream content is excluded from the published repository and reconstructed locally from the pinned source.

The migration variant is **agent-optimised**. Measurements and verification are specific to the pinned revisions and the single test host recorded in the evidence files. No upstream maintainers were contacted.
