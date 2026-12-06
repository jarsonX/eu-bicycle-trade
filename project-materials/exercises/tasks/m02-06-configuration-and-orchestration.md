# M02 Step 6 — Configuration And Orchestration

Prerequisite: accepted
[m02-05-total-minutes-for-room.md](m02-05-total-minutes-for-room.md).
Continue in `project-materials/exercises/workspaces/m02-reservations/`, using
its existing `.venv`. Edit
[mixed_reservations.py](../workspaces/m02-reservations/mixed_reservations.py).
Environment instructions remain in
[SETUP.md](../workspaces/m02-reservations/SETUP.md); no dependency changes are needed.

## Contents

- [Purpose And Scope](#purpose-and-scope)
- [Configuration Record](#configuration-record)
- [Implementation Task](#implementation-task)
- [Verification](#verification)
- [Submission And Acceptance](#submission-and-acceptance)

## Purpose And Scope

[DESIGN.md](../workspaces/m02-reservations/DESIGN.md) already specifies grouped
configuration and this execution order: configure, load, validate, calculate,
and print. The loader, validator, and calculation are implemented and reviewed.
Now connect them so the script reports the selected room's booked minutes.

Configuration holds the choices for a run. Orchestration is the code that calls
the existing functions in the required order and passes their results onwards.
Keep the calculation and validation rules in their existing functions.

This task makes two choices that were not fixed in the design: represent the
configuration with `RunConfig`, a `TypedDict`, and print the successful integer
total on its own line. No command-line parser, external configuration file,
logging setup, new module structure, or additional coordinating function is required.

## Configuration Record

Define `RunConfig` alongside `Reservation`, using the same `TypedDict` notation
you have already used. Its fields are:

| Field | Annotation | Meaning |
| --- | --- | --- |
| `input_path` | `Path` | The JSON input file to read. |
| `encoding` | `str` | The encoding passed to the loader. |
| `requested_room` | `str` | A nonblank room label, matched exactly. |

A value annotated as `RunConfig` is an ordinary dictionary at runtime. The type
declaration describes its keys and value types; it does not create configuration
values or validate them. Create the actual dictionary separately, as
`config: RunConfig`, inside the existing main guard.

Use the adjacent `reservations.json`, encoding `"utf-8"`, and room `"B"` as the
normal configuration. Preserve the existing `Path(__file__).with_name(...)`
approach so the input remains relative to the script's location. Move the current
run-specific module variables into this configuration and read its values by key.

## Implementation Task

1. Define `RunConfig` and construct the annotated `config` value as described above.
2. Reject a blank or whitespace-only configured room with `ValueError` before
   calculating. Use whitespace stripping only to check whether the label is blank;
   keep the actual label unchanged for matching.
3. Use the configuration's path and encoding to call `load_reservations`.
4. Pass the complete loaded export to `validate_reservations` before selecting
   a room or calculating a total. A bad record for another room must still fail.
5. Pass the validated data and configured room to `total_minutes_for_room`.
   Use its declared `requested_room` parameter. Print the returned integer
   instead of the list of dictionaries. Avoid duplicate literals in the function
   calls: changing a configuration value must change the corresponding run choice.
6. Leave loading, validation, and calculation exceptions uncaught for this step.
   An uncaught exception stops execution, reports a traceback, and gives the
   process a nonzero exit code. The current handler that only prints a caught
   validation error and then finishes normally does not satisfy this contract.

Keep execution under `if __name__ == "__main__":`. Importing the module must
still define the types and functions without reading the data file or printing.
Preserve the accepted function interfaces, their input-preservation behavior,
the bundled JSON, and the existing tests. No new function or type notation is
needed beyond the configuration record.

## Verification

Run terminal commands from the M02 workspace in PowerShell or CMD. They use
the environment directly and require no activation.

```console
.\.venv\Scripts\python.exe mixed_reservations.py
```

Check both the output and the process exit code. Immediately after each script
run, use `$LASTEXITCODE` in PowerShell or `echo %ERRORLEVEL%` in CMD.
Generic command syntax is in [COMMANDS.md](../../COMMANDS.md#scripts-and-modules).

Perform these four checks:

| Configuration/input | Expected behavior |
| --- | --- |
| Bundled JSON, room `"B"` | Print `75` on one line: the bundled B durations are 30 and 45 minutes. Exit 0. |
| Bundled JSON, room `"Z"` | Print `0`, since no reservation matches. Exit 0. |
| Bundled JSON, whitespace-only requested room | Raise `ValueError`, print no total, and exit nonzero. |
| Separate JSON file with a negative duration for room A and valid room B records; request B | Reject the complete export with `ValueError`, print no total, and exit nonzero. |

For the last check, make a separate local verification file, such as
`reservations_invalid.json`: copy the bundled data and change one room A duration
to a negative value. Temporarily select that file through `config`. Keep the
bundled JSON unchanged. After the checks, restore the normal configuration:
`reservations.json`, `"utf-8"`, and `"B"`.

Also run the existing regression suite:

```console
.\.venv\Scripts\python.exe -m pytest -q test_validation.py test_calculation.py
```

Expect the seven existing tests to pass. They check the individual functions;
the manual script checks above exercise their connection and failure behavior.
No additional automated tests are required for this step. Further automated
integration checks follow separately.

## Submission And Acceptance

Submit the saved Python file, the four script-run outputs and exit codes, and
the regression-test summary. The mentor reviews the configuration record,
use of its values, complete-export validation before calculation, output,
failure propagation, and import-safe main guard.

The learner implements this wiring and performs the checks. Code and observed
behavior count as reasoning evidence; discussion is needed only for a specific
unresolved gap. Acceptance requires the normal configuration to be restored,
all four script checks to behave as specified, and the seven existing tests
to remain passing. Preparing this task does not establish implementation or
execution evidence and does not complete M02 readiness.
