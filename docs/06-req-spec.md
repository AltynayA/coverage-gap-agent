# 6. Requirements Specification

## 6.1 Purpose and Scope

This document specifies the functional and non-functional requirements for an agentic AI system that improves unit test coverage for Python modules. The system extracts static constraints before generation, uses coverage feedback to drive iteration, and reports both coverage and mutation score. Requirements are derived from the literature review (Sections 3–4) and from the proposed system's technology choices.

## 6.2 Stakeholders

- **Primary user:** a Python developer who wants to improve test coverage on a module or package.
- **Secondary user:** a QA or test engineer who reviews generated tests before merging.
- **Project supervisor:** reviews deliverables and provides feedback at agreed checkpoints.

## 6.3 Functional Requirements

Priorities use MoSCoW (Must, Should, Could) model and each requirement has an acceptance criterion that can be verified.

### FR-1: Proactive static analysis (Must)

The system shall extract branch predicates, type constraints, and object-construction requirements from the module under test **before** the first LLM call, and inject them into the initial prompt.

**Acceptance criterion:** For a module with at least one conditional branch, the initial prompt contains the branch predicate for that branch. Verified by inspecting the prompt log for three sample modules.

### FR-2: Coverage measurement (Must)

The system shall measure line and branch coverage after each generation round using SlipCover.

**Acceptance criterion:** The coverage report contains separate line and branch percentages. Verified by running the system on a module with known coverage and comparing against a manual `coverage.py` run.

### FR-3: Iterative generation loop (Must)

The system shall repeat the generate → execute → measure → re-prompt cycle until a stopping condition is met. Stopping conditions: coverage reaches 100%, no coverage improvement across N consecutive iterations (default N = 3), or the time or token budget is exhausted.

**Acceptance criterion:** The loop runs at least two iterations on a module that does not reach 100% coverage in the first iteration. Verified by log inspection.

### FR-4: Execution feedback and repair (Must)

The system shall execute generated tests after each round and feed failing test error messages back into the next prompt.

**Acceptance criterion:** When a generated test fails, the next prompt contains the error message. Verified by inspecting the prompt log for a module where a first-round test fails.

### FR-5: Test output format (Must)

The system shall write generated tests as pytest-compatible Python files.

**Acceptance criterion:** Generated tests run under `pytest` without modification. Verified by executing the generated files in a clean environment.

### FR-6: Coverage and mutation reporting (Should)

The system shall report line coverage, branch coverage, and mutation score per module, and an aggregate over the benchmark suite.

**Acceptance criterion:** The final report contains all three metrics for each module and an aggregate row. Verified by running on the CodaMosa benchmark subset and checking the report format.

### FR-7: Benchmark harness (Should)

The system shall be runnable on the CodaMosa benchmark suite and on the Pynguin benchmark, so that its coverage can be compared against baselines run under the same conditions.

**Acceptance criterion:** A single command runs the system on a specified benchmark subset and writes results in a CSV file with columns matching the baseline reports.

### FR-8: Configuration for LLM and budget (Should)

The system shall expose configuration for the LLM model, temperature, token budget per module, and time budget per module.

**Acceptance criterion:** Changing the model in the configuration file changes the model used in the API call, with no code change.

### FR-9: Prompt and result logging (Must)

The system shall log every prompt sent to the LLM and every response received, with timestamps and token counts.

**Acceptance criterion:** A log file exists for each run, containing one entry per prompt with the fields above.

## 6.4 Non-Functional Requirements

### NFR-1: Coverage improvement (Should)

The system shall achieve combined line and branch coverage at least 5 percentage points higher than CoverUp.

**Acceptance criterion:** Both tools run 3 times on the same 30 or more CodaMosa modules with the same LLM version, token budget and Python version. The mean per-module difference (using the mediual of 3 runs) is reported, whether or not the target is met.

### NFR-2: Measurement overhead (Must)

The coverage measurement tool shall add negligible per-execution overhead, so that the loop can run many iterations within the time budget.

**Acceptance criterion:** SlipCover is used. Measured overhead per test execution is below 10% of native execution time on a representative module.

### NFR-3: Reproducibility (Must)

The system shall record everything needed to repeat an experiment produce the same results: configuration, model version, temperature, and seed, code commit, package versions, prompts and responses

**Acceptance criterion:** An experiment can be rerun from its saved configuration. Because LLM outputs vary, results are reported as median, minimum and maximum over 3 runs.

### NFR-4: Fault detection (Should)

The system shall report mutation score alongside coverage, so that test quality is assessed on both dimensions.

**Acceptance criterion:** Mutation score is included in the final report for every module where a mutation tool (e.g., mutmut) can run.

### NFR-5: Time budget (Should)

The system shall complete one module within a configurable time budget (default 10 minutes), including LLM calls and test execution.

**Acceptance criterion:** The system terminates within the budget for 90% of modules in a 30-module run. Verified by log timestamps.

### NFR-6: Cost control (Should)

The system shall report token consumption per module and enforce a configurable token budget.

**Acceptance criterion:** The system stops generation for a module when the token budget is exhausted and records the reason in the log.

### NFR-7: Maintainability (Could)

The static analysis, generation, and coverage measurement components shall be separate modules with defined interfaces, so that any one can be replaced without changing the others.

**Acceptance criterion:** Each component has a documented interface. Replacing the coverage tool requires changes only in the coverage module.

## 6.5 Traceability to Literature Review

| Requirement | Source |
|---|---|
| FR-1 | Sections 3.3.4, 3.6 (static analysis timing gap) |
| FR-2 | Section 3.3.1 (coverage feedback) |
| FR-3, FR-4 | Sections 3.3.1, 3.3.2 (coverage and execution feedback) |
| FR-5 | Section 3.3.1 (CoverUp, TestWeaver) |
| FR-6, NFR-4 | Sections 3.3.3, 3.4.3 (coverage and mutation are complementary) |
| FR-7 | Section 3.4 (baselines) |
| NFR-1 | Sections 3.6, 4.4 (research gap) |
| NFR-2 | Section 5.2 (measurement overhead) |
| NFR-6 | Section 3.4.1 (cost of LLM calls) |

## 6.6 Priorities Summary

| Priority | Count | Requirements |
|---|---|---|
| Must | 8 | FR-1, FR-2, FR-3, FR-4, FR-5, FR-9, NFR-2, NFR-3 |
| Should | 7 | FR-6, FR-7, FR-8, NFR-1, NFR-4, NFR-5, NFR-6 |
| Could | 1 |  NFR-7 |

Must requirements define the minimum viable system in case of time pressure. Should requirements define the version needed for the full evaluation. The Could requirements are additional improvements.