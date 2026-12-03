# Learning Progress

Updated: 2026-12-03 (Europe/Warsaw).

## Current State

- Phase: independent exercises. Active unit: M02 — Engineering Concepts And
  Readiness, started 2026-11-13.
- Status: restore a local environment on the new computer, then resume the
  pending validator-test task. M02 readiness is not established; M03/main-project
  work has not started.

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
- Pending: learner-owned `test_validation.py` under
  [m02-04-validation-tests.md](exercises/tasks/m02-04-validation-tests.md), with
  four isolated exception cases: cross-room duplicate ID, wrong unit, negative
  duration, and zero duration. The file is not present yet.
- Later M02 work remains: calculation, configuration/orchestration, further
  positive/integration checks, and learner reasoning or an independently tested
  change before readiness acceptance.
- Environment recovery is documented independently in M02's
  [SETUP.md](exercises/workspaces/m02-reservations/SETUP.md) and
  [requirements-dev.txt](exercises/workspaces/m02-reservations/requirements-dev.txt).
  M02's notebook pins and pip 26.2.2 came from synced package-directory metadata;
  pytest 9.2.0 and its dependencies use accepted M01 pins.
  A fresh M02 installation, dependency compatibility, pytest execution, and
  notebook/kernel execution on this computer remain unverified.
- Latest runtime check, 2026-12-03: mentor used local Python 3.15.2 independently
  of synced venvs. M01 printed `50`; M02 printed four valid records with IDs
  101–104 from [reservations.json](exercises/workspaces/m02-reservations/reservations.json).
  M02 does not yet print a room total. Its current caught-error handler can print
  a validation failure while exiting with status 0.

## Next Action

1. Guide the learner through M02's local environment creation in a fresh clone
   using its SETUP and own requirements. Review interpreter/pip paths, installed
   versions, `pip check`, current script output, and notebook kernel selection
   when used. Recreating environments does not reset M01 acceptance.
2. Resume the assigned validator-test task. Review the saved four tests, isolated
   learner-chosen data, `pytest.raises(ValueError)`, return annotations, actual
   collection/pass output, and the learner's expected-behavior explanation.
