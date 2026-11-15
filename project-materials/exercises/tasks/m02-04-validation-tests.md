# M02 Step 4 — Write Validator Exception Tests

The validation implementation is accepted. Work in
`project-materials/exercises/workspaces/m02-reservations/` and create
`test_validation.py` alongside `mixed_reservations.py`.
The validated behavior is specified in
[m02-03-validate-reservations.md](m02-03-validate-reservations.md).

## Contents

- [Environment](#environment)
- [Expected Exceptions](#expected-exceptions)
- [Task](#task)
- [Submission And Review](#submission-and-review)

## Environment

Use M02's existing `.venv`. The mentor's availability check found pytest absent.
Install the same pytest version already used in M01, then inspect its version.

```console
.\.venv\Scripts\python.exe -m pip install pytest==9.2.0
```

```console
.\.venv\Scripts\python.exe -m pytest --version
```

Run these separately from the M02 workspace in PowerShell or CMD. Installation
changes this environment and may download packages. Expect `pytest 9.2.0` from
the version command. Reusable commands are maintained in
[COMMANDS.md](../../COMMANDS.md#run-the-m02-validation-tests).

## Expected Exceptions

`pytest.raises` checks whether the code inside its indented `with` block raises
the expected exception type. The test passes when the expected exception occurs.
Normal completion of that block makes the test fail, and an unexpected exception
type also fails the test.

The following separate example tests conversion of invalid integer text.

```python
import pytest


def test_invalid_integer_text() -> None:
    with pytest.raises(ValueError):
        int("abc")
```

The reservation tests use this exception-assertion syntax with the learner's
chosen inputs and validator call. Pytest discovers and calls test functions
whose names start with `test_`. Annotate their return type as `None`.
These are unit tests because they exercise the validator directly with in-memory
records.

The syntax follows the official pytest documentation.
[Expected exceptions](https://docs.pytest.org/en/stable/how-to/assert.html#assertions-about-expected-exceptions)

## Task

Import `pytest`, `Reservation`, and `validate_reservations` from their respective
modules. Create four separate tests covering the following cases.

1. Two reservations in different rooms share one reservation ID.
2. A reservation has a duration unit other than `"minutes"`.
3. A reservation has a negative duration.
4. A reservation has zero duration, protecting the corrected boundary case.

Each test prepares its own small `list[Reservation]` inside the test function.
Choose the record values yourself. Give each dataset exactly the intended
business-rule violation, with the remaining fields valid under the shared
contract. Use `pytest.raises(ValueError)` around the direct validator call.
The sample JSON remains separate from these test inputs.

## Submission And Review

From the same M02 workspace, run the following command.

```console
.\.venv\Scripts\python.exe -m pytest -q test_validation.py
```

All four tests should be collected and pass. Submit the saved file and terminal
summary. Explain the input defect and expected behavior for each test during
review. Review covers isolated input construction, exception assertions, and
actual execution. Further positive/boundary and integration checks follow this
first testing step.
