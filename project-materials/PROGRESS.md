# Learning Progress

Updated: 2026-12-06 (Europe/Warsaw).

## Current State

- Phase: independent exercises. Active unit: M02 — Engineering Concepts And
  Readiness, started 2026-11-13.
- Status: m02-04 validator tests accepted, 2026-12-03; m02-05 calculation
  accepted, 2026-12-06. Active task: m02-06 configuration/orchestration,
  assigned 2026-12-06; learner implementation and verification pending.
  Local M02 environment verification
  confirmed by the learner. M02 readiness is not established;
  M03/main-project work has not started.

| Unit | Status | Retained acceptance evidence |
| --- | --- | --- |
| M00 | Complete; owner authorized M01 on 2026-11-07 | All 11 theory parts delivered and conceptually reviewed. Final review: [m00-11-understanding-feedback.md](exercises/feedback/m00-11-understanding-feedback.md). This establishes introductory coverage, not practical mastery. |
| M01 | Complete, 2026-11-08 | Learner-created code and three pytest tests in [test_reservations.py](exercises/workspaces/m01-reservations/test_reservations.py); learner-reported fresh `.venv-repro` installation matched all 31 pins, printed `50`, and reported `3 passed`. Python 3.15.2 / pip 26.3. Interpreter-selection explanation and guided Git/file-selection review accepted; mentor confirmed pip location. Reproduction used the earlier Windows host, not a clean clone or another platform. |

M01 assistance included the generator/TypedDict reference, pytest configuration,
and mentor-authored setup documentation; do not describe these as independently
designed. Independent manual expected-value reasoning was not separately recorded.
Do not reopen completed M00/M01 checks.

Owner choices affecting continuation:

- Refresh Python syntax and modular design through practical exercises, without
  a separate preliminary refresher course.
- Transfer work through Git and recreate environments locally on each computer.
  Existing OneDrive-synced environments are still used on the earlier computer;
  leave them intact.
- Assess reasoning already demonstrated in learner-written code; request further
  explanation only for a specific unresolved gap, rather than a restatement of
  correctly implemented task cases.

## Active Work And Evidence

Workspace: `project-materials/exercises/workspaces/m02-reservations/`.

- Design accepted: separate loading/validation, whole-export validation, explicit
  room selection for calculation, and an integer minute result. The learner chose
  the responsibility split; interface notation was guided. See
  [DESIGN.md](exercises/workspaces/m02-reservations/DESIGN.md).
- Implementation accepted through
  [m02-03-validate-reservations.md](exercises/tasks/m02-03-validate-reservations.md):
  typed record, loader, import guard, revised validator, and filtering helper in
  [mixed_reservations.py](exercises/workspaces/m02-reservations/mixed_reservations.py).
  The learner implemented corrections; the mentor supplied interfaces, hints, and
  the discussed filtering reference.
- Historical mentor checks on the earlier computer covered loader read/parse
  behavior and errors, import without file I/O, ten valid/invalid validation
  scenarios, and filtering for selected/absent rooms and empty input. Validation
  rejects duplicate IDs, wrong units, nonpositive durations, and blank labels;
  errors identify affected IDs. Inputs were preserved. These checks are not
  learner-written automated-test evidence.
- Learner-created [test_validation.py](exercises/workspaces/m02-reservations/test_validation.py)
  contains four isolated cases: cross-room duplicate ID, wrong unit, negative
  duration, and zero duration. Mentor review on 2026-12-03 accepted isolated
  in-memory inputs, imports, `-> None` annotations, and direct validator calls
  inside `pytest.raises(ValueError)`. The learner corrected exception assertions
  after a mentor example and import explanation. Mentor ran the task's pytest
  command from M02 using its `.venv`: `4 passed in 0.02s` (exit 0). This is a
  mentor execution, not a learner-reported run or full environment reproduction.
  [m02-04-validation-tests.md](exercises/tasks/m02-04-validation-tests.md)
  is accepted: the learner's isolated datasets and exception assertions
  demonstrate the required case selection and expected failure behavior.
  No additional verbal restatement is required for these demonstrated cases.
- Latest accepted task: [m02-05-total-minutes-for-room.md](exercises/tasks/m02-05-total-minutes-for-room.md),
  2026-12-06.
  Learner implemented the calculation and three tests in
  [test_calculation.py](exercises/workspaces/m02-reservations/test_calculation.py)
  and reported a passing run. After mentor feedback, the learner corrected the
  parameter name to `requested_room`. Mentor reran the combined suite using M02's
  `.venv`: `7 passed in 0.03s` (exit 0); a keyword-call probe returned `0` (exit 0).
  Behavior, annotations, preserved inputs, the interface, and independent test
  data/expected values are accepted. See
  [m02-05-calculation-feedback.md](exercises/feedback/m02-05-calculation-feedback.md).
- Active task: [m02-06-configuration-and-orchestration.md](exercises/tasks/m02-06-configuration-and-orchestration.md).
  Mentor specified a `RunConfig` TypedDict, main-guard wiring, integer output,
  and failure propagation, following the accepted design. Learner implementation,
  four manual script checks, and the regression run are pending.
- After m02-06, M02 work remains: further positive/integration checks,
  and learner reasoning or an independently tested
  change before readiness acceptance.
- Environment verification accepted: on 2026-12-06, the learner confirmed that
  verification passed and the local M02 `.venv` works. Environment setup no
  longer blocks continuation. Setup and dependencies are documented in M02's
  [SETUP.md](exercises/workspaces/m02-reservations/SETUP.md) and
  [requirements-dev.txt](exercises/workspaces/m02-reservations/requirements-dev.txt).
  M02's notebook pins and pip 26.2.2 came from synced package-directory metadata;
  pytest 9.2.0 and its dependencies use accepted M01 pins.
- Historical mentor runtime check, 2026-12-03: local Python 3.15.2 was used independently
  of synced venvs. M01 printed `50`; M02 printed four valid records with IDs
  101–104 from [reservations.json](exercises/workspaces/m02-reservations/reservations.json).
  M02 did not yet print a room total. Its caught-error handler could print
  a validation failure while exiting with status 0.

## Next Action

**Current task: m02-06 — Configuration And Orchestration.**

Implement [m02-06-configuration-and-orchestration.md](exercises/tasks/m02-06-configuration-and-orchestration.md)
in [mixed_reservations.py](exercises/workspaces/m02-reservations/mixed_reservations.py):
add `RunConfig` and wire configure → load → validate → calculate → print under
the main guard. Then submit the saved file, the task's four script-run outputs
and exit codes, and the combined validation/calculation test summary for review.
