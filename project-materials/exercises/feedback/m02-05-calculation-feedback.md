# M02 Step 5 — Calculation Review

Reviewed: 2026-12-06 (Europe/Warsaw).
Task: [m02-05-total-minutes-for-room.md](../tasks/m02-05-total-minutes-for-room.md).

## Decision

Accepted on 2026-12-06. The learner implemented the function and three required
tests, then corrected the parameter name after mentor feedback. Calculation
behavior, the declared interface, and the test cases satisfy m02-05. No source
or test changes were made by the mentor during this review.

## Evidence

- [mixed_reservations.py](../workspaces/m02-reservations/mixed_reservations.py):
  the calculation sums durations only for exact room-label matches, returns an
  integer, and yields zero for empty input or no match. It leaves the input list
  and records unchanged and performs no loading, validation, or printing.
  Both arguments and the return value have type annotations.
- [test_calculation.py](../workspaces/m02-reservations/test_calculation.py):
  three annotated tests cover the requested cases with local data and literal
  expected values. The first selects room B's 10 and 20 minutes, expecting 30,
  while excluding room A's records. The other cases expect zero. This demonstrates
  case selection and an independent expected total; no verbal restatement is needed.
- The learner reported that all tests passed. After the learner's parameter-name
  correction, the mentor independently reran
  `.\.venv\Scripts\python.exe -m pytest -q test_validation.py test_calculation.py`
  from the M02 workspace: `7 passed in 0.03s`, exit 0. This covers the four existing
  validation tests and the three calculation tests.
- A separate final mentor probe using `reservations=[]` and `requested_room="B"`
  returned `0`, exit 0. Signature inspection confirmed
  `(reservations: list[Reservation], requested_room: str) -> int`.

## Interface Review

The learner renamed the second parameter and its use in the filter condition
from `room` to the declared `requested_room`, preserving the record key `"room"`.
This resolved the keyword-call mismatch identified in the initial review.

Python keyword arguments use parameter names, so those names are part of the
call interface. The positional test calls continue to work after this correction.
