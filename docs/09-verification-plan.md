# 9. Verification and Evaluation Plan

## 9.1 Verification of Requirements

The system will be tested to ensure it meets the functional and non-functional requirements defined in Section 6. The primary verification method is checking the acceptance criteria for each requirement, supplemented by unit tests.

| Requirement | Priority | Verification | Pass condition |
|---|---|---|---|
| FR-1 Proactive analysis | Must | Inspect the initial prompt for three sample modules | Every branch predicate appears in the first prompt |
| FR-2 Coverage measurement | Must | Compare with a manual `coverage.py` run | Separate line and branch percentages; they match, or differences are explained |
| FR-3 Iterative loop | Must | Inspect the log for a module below 100% after round one | At least two iterations; stops on a defined condition |
| FR-4 Execution feedback | Must | Inspect the next prompt after a failing test | Error message is included |
| FR-5 pytest output | Must | Run generated files in a clean environment | Run under `pytest` without edits |
| FR-6 Reporting | Should | Run on a benchmark subset and check the report | Line, branch and mutation score per module, plus an aggregate |
| FR-7 Benchmark harness | Should | Run a benchmark subset with one command | CSV file with columns matching the baseline reports |
| FR-8 Configuration | Should | Change settings in the configuration file only | New model and limits are used without code changes |
| FR-9 Logging | Must | Inspect the log of a run | One entry per prompt with response, timestamp and token count |
| NFR-1 Coverage improvement | Should | Compare with CoverUp (Sections 9.4 and 9.5) | At least 5 percentage points higher (target) |
| NFR-2 Overhead | Must | Time a test suite with and without SlipCover | Overhead below 10% |
| NFR-3 Reproducibility | Must | Rerun an experiment from its saved configuration | Rerun starts without manual changes; all required fields are recorded |
| NFR-4 Fault detection | Should | Check the final report | Mutation score for every module where mutmut can run |
| NFR-5 Time budget | Should | Check timestamps in a 30-module run | At least 90% of modules finish within the budget |
| NFR-6 Cost control | Should | Run with a small token budget | Generation stops and the reason is logged; token use is reported |
| NFR-7 Maintainability | Could | Review interfaces; replace the coverage tool | Changes are limited to the coverage module |

Unit tests cover the static analyzer (on hand-written modules with known constraints), the prompt builder, the coverage delta calculation, and each stopping condition.

## 9.2 Outcome Metrics

- **Line and branch coverage** (primary, per NFR-1)
- **Mutation score** via mutmut (secondary, per NFR-4), since coverage alone overstates test quality
- **First-round coverage**, which isolates the effect of proactive analysis
- **Valid test rate**, the share of generated tests that are collected and pass
- **Tokens and time per module**, for cost and time budgets (NFR-5, NFR-6)

## 9.3 Measurement Conditions

Every run records the configuration, model version, temperature, seed (if supported), code commit, per-module token and time budgets (10 minutes by default), stopping condition (100% coverage, no improvement for three iterations, or budget exhausted), Python and library versions, benchmark module list, prompts and responses.
 
The prompting strategy is held fixed, as established in Section 3.2.1. LLM outputs can differ between identical runs, so each experiment is run 3 times. For each module, the median, minimum and maximum are reported.

## 9.4 Benchmark and Baselines

- **Benchmark:** At least 30 modules from the CodaMosa suite (NFR-1), plus the Pynguin benchmark for comparison (FR-7).
- **CoverUp:** The direct comparison for NFR-1. It uses a coverage-driven loop, adds imports and a code excerpt to the first prompt, and lets the LLM request further context.
- **Pynguin (DynaMOSA):** The search-based coverage floor (Section 3.4.1).
- **Ablation:** The proposed system with proactive analysis disabled. This tests the central claim directly.

All systems run on the same modules, Python version and hardware. LLM-based systems also use the same model and token budget. Published results are not used for comparison, since they were measured under different conditions.

## 9.5 Success Criteria

| Criterion | Target |
|---|---|
| Line+branch coverage vs. CoverUp (NFR-1) | Mean per-module difference of at least 5 percentage points, same token budget|
| Coverage vs. Pynguin | Higher on the same modules |
| First-round coverage vs. ablation | Higher with proactive analysis enabled |
| Reproducibility (NFR-3) | Every experiment can be rerun from its saved configuration |

Results that miss a target are reported with an explanation.

## 9.6 Limitations

The benchmark consists of published modules, so results may not generalize to industrial codebases. LLM output depends on the model version used. Mutant sampling may be needed for large modules, and the evaluation covers unit tests only.