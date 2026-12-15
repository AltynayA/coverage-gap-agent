# Prior-Work Snapshot

**Recorded:** 9 Dec 2026

## Baseline
- **Commit:** `c3a9876f81420de1b0e34ea89bfa488e62337841` (22 Oct 2026), "CGA-10: Add project management and risks section"
- **Tags:** `prob-period-1` (pre-defense 1 submission) and `capstone-start` (course baseline)

## Existing before the course
Project proposal, evidence of relevance (3 interviews), literature review, systems and technology comparison, requirements (FR-1 to FR-9, NFR-1 to NFR-7), architecture diagrams, UX mockup, verification plan, risk table. 34 commits.

## Not existing
Source code (`src/` and `tests/` held only `.gitkeep`), CI, PR template, benchmark runs, results.

## Known issues at kickoff
- README file names did not match the docs
- Requirement priority counts were wrong and requirement sections misnumbered
- Typos across several docs
- Scope contradiction in the proposal (VS Code extension listed as both in and out of scope)
- No supervisor feedback file
- No branch protection on `main`, no PR template, no CI

## Risks at kickoff
Taken from `docs/10-pm-risks.md`:
- **LLM API cost exceeds budget** (medium likelihood, high impact): per-module token budget, response caching, cheaper models during development
- **Non-deterministic output hurts reproducibility** (high, medium): fixed seed and temperature, repeated runs with reported variance
- **Baselines hard to configure identically** (medium, high): start baseline setup early and document the configuration
- **Time pressure** (medium, high): cut scope using the Must/Should/Could priorities
- **Delayed supervisor feedback** (medium, medium): send deliverables early

## How to verify
`git checkout capstone-start` shows the repository exactly as it was before course work began.
Repository: https://github.com/AltynayA/coverage-gap-agent

## Work done after the snapshot
- PR #6 (CGA-23): PR template and placeholder test
- PR #7 (CGA-23): CI workflow and PR template file name fix
- PR #10 (CGA-24): README names and typos, requirement counts and numbering, supervisor feedback placeholder
- CGA-22: charter, MVP, snapshot and responsibilities docs, README capstone section, and fixes to two diploma docs (proposal scope contradiction, tag name in the PM section)

## Verification
`git log --no-merges --oneline capstone-start..HEAD` lists all course work.