# Project Charter

**Project:** AI Agent for Automated Code Coverage Gap Detection and Unit Test Generation
**Student:** Altynay Ayazbayeva (individual project)
**Supervisor:** Praveen Kumar
**Course:** Capstone Project (CP 2026), CLO1 and CLO3

## 1. Problem statement
Developers use code coverage to find untested code, but finding the gaps and writing tests for hard-to-reach branches is slow, manual and error-prone. In discussions with three junior Python developers, all named lack of time, hard-to-reach branches and complex conditions as the main blockers, and all said they need "meaningful assertions" to trust a test (see `02-evidence-of-relevance.md`). Existing LLM tools such as CoverUp apply static analysis only reactively, during the loop, so the constraints needed for the first test are found through failed attempts (see `04-existing-systems-comparison.md`).

## 2. Stakeholders

| Stakeholder | Role / interest | Influence | Engagement Strategy |
|---|---|---|---|
| Instructor | Evaluates alignment with CLO1/CLO3, MVP quality, and sprint progress | High | Demos and assignment reviews |
| Diploma Supervisor | Advises on scope, technology and sources; confirms the MVP cut | High | Checkpoints and written feedback |
| Author | Sole developer, analyst and QA | High | Daily board updates |
| Target End User (Python developer) | Primary users; want higher coverage with trustworthy tests | Medium | MVP demo scenarios |
| QA / test engineers | Secondary users; review generated tests | Low | Review of sample output |

## 3. Objectives
- **Academic:** show project initiation, MVP scoping, workspace governance and traceable individual work.
- **Product:** a Python CLI agent that extracts branch constraints before the first LLM call, measures coverage with SlipCover, loops generate, execute, measure and re-prompt, and outputs pytest-compatible tests.
- **Research:** test whether proactive static analysis improves coverage compared with a reactive baseline (CoverUp) and an ablation.

## 4. Scope

| In scope | Out of scope (deferred) |
|---|---|
| Python modules, unit tests only | Integration and end-to-end tests |
| Static analyzer for branch predicates and types | VS Code extension (diploma phase) |
| SlipCover line and branch coverage | Chat assistant, GUI, cost optimization |
| Iterative loop with execution feedback | Full 30-module benchmark with Pynguin |
| pytest output and CLI | Mutation score (MutPy) |
| Small evaluation vs CoverUp and an ablation | Non-Python languages |

The diploma project as a whole still includes the VS Code extension, mutation scoring and the 30-module benchmark (see README).

## 5. Success criteria

| # | Criterion (pass condition) | Evidence |
|---|---|---|
| SC-1 | Supervisor confirms the charter and MVP | `11-supervisor-feedback.md` |
| SC-2 | `main` is protected, PR template and CI are active | Screenshots, repo settings |
| SC-3 | For 3 sample modules, the first prompt contains every branch condition | Automated test that asserts each predicate appears in the first prompt |
| SC-4 | Agent coverage matches a manual coverage.py run | Comparison output |
| SC-5 | The loop runs at least 2 rounds on a module below 100% and stops on a defined condition | Run log |
| SC-6 | Generated tests run under pytest without edits in a clean environment | CI run |
| SC-7 | On at least 10 CodaMosa modules, coverage is at least equal to CoverUp under the same token budget | Results CSV |
| SC-8 | Every commit and PR references a ticket ID | Git log |

SC-7 is the capstone-level check. The diploma requirement NFR-1 (at least 30
CodaMosa modules, at least 5 percentage points above CoverUp under the same
token budget) still applies to the full project.