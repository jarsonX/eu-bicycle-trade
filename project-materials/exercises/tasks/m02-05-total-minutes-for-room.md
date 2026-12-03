# M02 Step 5 — Calculate Booked Minutes For A Room

Prerequisite: [m02-04-validation-tests.md](m02-04-validation-tests.md) is
accepted. Continue in `project-materials/exercises/workspaces/m02-reservations/`.
Use the existing M02 `.venv`; no new dependencies are required. Environment
instructions are in [SETUP.md](../workspaces/m02-reservations/SETUP.md).

## Contents

- [Goal And Interface](#goal-and-interface)
- [Implementation](#implementation)
- [Tests](#tests)
- [Run And Review](#run-and-review)

## Goal And Interface

Implement the calculation agreed in
[DESIGN.md](../workspaces/m02-reservations/DESIGN.md). The input represents
reservations for one fictional day; each record is one reservation. Calculate
booked minutes for one requested room.

```python
def total_minutes_for_room(
    reservations: list[Reservation],
    requested_room: str,
) -> int:
```

The caller supplies reservations that have already passed whole-export
validation and a nonblank requested room. Return an integer total in minutes.
An empty list or a room with no matching reservations produces `0`. Match room
labels exactly, including case, and leave the input list and records unchanged.

## Implementation

Add the function to
[mixed_reservations.py](../workspaces/m02-reservations/mixed_reservations.py).
You may use your existing `filter_reservations` helper or select the matching
records inside the calculation. Choose the implementation yourself.

This function only calculates a result from its arguments. Loading, validation,
printing, and configuration remain separate responsibilities. Connecting the
function to the main execution flow belongs to the next step.

## Tests

Create `test_calculation.py` next to `mixed_reservations.py`. Import `Reservation`
and `total_minutes_for_room` from that module. Write three separate test
functions with `-> None` annotations:

1. A list containing at least two reservations for the requested room and at
   least one for another room. Only the requested room contributes to the total.
2. A nonempty list with no reservations for the requested room. Expect `0`.
3. An empty list. Expect `0`.

Choose your own small valid datasets inside the tests, independently of the
sample JSON. Before running the first test, manually add the matching durations
and write that expected integer in its assertion. Do not calculate the expected
value by calling the function under test or repeating its calculation in the
assertion. These tests check returned values with `assert`, as in M01.

## Run And Review

From the M02 workspace in Windows PowerShell or CMD, run:

```console
.\.venv\Scripts\python.exe -m pytest -q test_validation.py test_calculation.py
```

With the existing four validation tests and the three new calculation tests,
expect `7 passed`. Extra tests may increase the count. The command may create
local Python/pytest caches. It is also recorded in
[COMMANDS.md](../../COMMANDS.md#run-the-m02-validation-and-calculation-tests).

Submit the saved implementation and tests with the terminal summary. Acceptance
requires the agreed calculation behavior, preserved inputs, annotated functions,
independent expected values, and passing validation and calculation tests.
The code and test choices count as reasoning evidence; discussion is needed
only for a specific unresolved issue found during review.
