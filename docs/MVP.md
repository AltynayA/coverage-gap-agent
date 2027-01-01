# Agreed MVP

**Status:** pending supervisor confirmation, submitted for confirmation on 24.10.2026

| ID | Feature | Priority | Definition of Done | Ticket |
|---|---|---|---|---|
| MVP-1 | Static analyzer: branch predicates and types | Must Have | Predicates for 3 sample modules appear in the first prompt | CGA-12 |
| MVP-2 | SlipCover coverage module | Must Have | Line and branch % match coverage.py; overhead below 10% | CGA-13 |
| MVP-3 | Generate, execute, measure loop with stop conditions | Must Have | At least 2 iterations; stops at 100%, no improvement for 3 rounds, or time or token budget | CGA-14 |
| MVP-4 | Execution feedback and repair | Must Have | A failing test's error appears in the next prompt | CGA-14 |
| MVP-5 | pytest output and CLI | Must Have | Generated tests pass in a clean venv | CGA-15, CGA-19 |
| MVP-6 | CI pipeline | Must Have | Checks pass on PRs | CGA-23 |
| MVP-7 | Prompt,response and run logging | Must Have | Each prompt and response is logged withtimestamp and token count | CGA-30 |
| MVP-8 | Mini-evaluation vs CoverUp and ablation | Should Have | CSV for 3 configurations | CGA-16, CGA-21 |
| MVP-9 | VS Code extension | Won't Have (v1) | Deferred: needs a working, evaluated core first | CGA-20 |
| MVP-10 | Mutation score, 30-module benchmark, Pynguin baseline | Won't Have (v1) | Deferred to the diploma phase | CGA-17, part of CGA-21 |
| MVP-11 | LLM and budget config | Should Have | Changing the model in config changes the API call | CGA-18 |

Priority mapping: Must Have = board P1, Should Have = board P2.

## Deferred (out of the initial release)
These items stay in the diploma project. They are deferred only for the capstone iteration.
- **VS Code extension (CGA-20):** Must Have for the diploma, deferred here because it needs a working, evaluated core first.
- **Mutation score, 30-module benchmark, Pynguin baseline (CGA-17, part of CGA-21):** Should Have for the diploma, moved to the diploma phase.

## Rationale
The course has 150 hours and is graded on a working, tested and evaluated solution. The core loop tests the research hypothesis, while the IDE layer adds effort without new evidence. Including it would put the core at risk.