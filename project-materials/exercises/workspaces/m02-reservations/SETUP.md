# Development Setup

Recreate this workspace's local Python environment after cloning or downloading
the repository on another Windows computer, then run the current script and use
the development notebook. This procedure does not require another workspace's
environment or setup notes.

## Table Of Contents

- [Prerequisites](#prerequisites)
- [Install Python](#install-python)
- [Setup](#setup)
- [Verify Installation](#verify-installation)
- [Visual Studio Code](#visual-studio-code)
- [Usage](#usage)

## Prerequisites

- Windows and PowerShell or Command Prompt (CMD).
- A local clone or downloaded copy of this repository, outside a folder synced
  between computers. Start navigation commands from its root directory.
- Internet access to install Python and download packages.
- Python 3.15.2, installed as described below.
- Optional: Visual Studio Code with the Microsoft Python extension; add the
  Microsoft Jupyter extension to work in `dev.ipynb`.

Package versions are pinned in [requirements-dev.txt](requirements-dev.txt).
Python and pip versions are recorded separately. Create an independent `.venv`
on each computer; environment directories are excluded by the root `.gitignore`.

## Install Python

Run these commands from any directory in PowerShell or CMD. If Python Install
Manager is absent, open [Python downloads](https://www.python.org/downloads/),
download **Python Install Manager** for Windows, run the downloaded installer,
and select **Install**. Open a new terminal after installation.

Install the exact workspace runtime:

```console
pymanager install 3.15.2
```

```console
pymanager exec -V:3.15.2 --version
```

Expect `Python 3.15.2`. If it is already installed, only the version check is
needed. `pymanager` explicitly selects Python Install Manager, avoiding a possible
collision between `py` and the older Python Launcher. `venv` is included with
Python; no separate venv package installation is needed.

Source: [Python on Windows](https://docs.python.org/3/using/windows.html).

## Setup

From the repository root, navigate to this workspace.

PowerShell:

```powershell
Set-Location 'project-materials/exercises/workspaces/m02-reservations'
```

Command Prompt (CMD):

```bat
cd project-materials\exercises\workspaces\m02-reservations
```

Run each command separately and stop if a command fails. On a fresh clone,
`.venv` is absent. If one already exists, inspect which computer/interpreter it
belongs to before proceeding; do not overwrite or reuse a copied environment.

Create this workspace's virtual environment:

```console
pymanager exec -V:3.15.2 -m venv .venv
```

Install the recorded pip version and pinned packages:

```console
.\.venv\Scripts\python.exe -m pip install pip==26.2.2
```

```console
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

All commands above run from `project-materials/exercises/workspaces/m02-reservations/`.
The explicit interpreter path works without activation. Only this workspace's
environment is the target of the pip commands. The requirements include pytest
and notebook support; no global package installation or copy of another
environment is needed. Keep source files, JSON input, and notebooks outside `.venv`.

## Verify Installation

Run each command from this workspace directory:

```console
.\.venv\Scripts\python.exe -c "import sys; print(sys.executable)"
```

Expect a path ending in `m02-reservations\.venv\Scripts\python.exe`.

```console
.\.venv\Scripts\python.exe --version
```

```console
.\.venv\Scripts\python.exe -m pip --version
```

```console
.\.venv\Scripts\python.exe -m pytest --version
```

```console
.\.venv\Scripts\python.exe -c "import ipykernel; print(ipykernel.__version__)"
```

```console
.\.venv\Scripts\python.exe -m pip check
```

Expected versions:

| Tool | Version |
| --- | --- |
| Python | 3.15.2 |
| pip | 26.2.2 |
| pytest | 9.2.0 |
| ipykernel | 7.4.0 |

The pip path must be inside this workspace's `.venv`; `pip check` should report
`No broken requirements found.` To inspect installed versions, run:

```console
.\.venv\Scripts\python.exe -m pip freeze
```

Compare package names and versions with [requirements-dev.txt](requirements-dev.txt),
ignoring comments and ordering. pip itself is omitted from freeze by default.
Keep the recorded pins when diagnosing differences; a successful installation
does not replace the script and notebook checks below.

## Visual Studio Code

Open the cloned repository folder. Press `Ctrl+Shift+P`, run **Python: Select
Interpreter**, choose **Enter interpreter path...** and **Find...**, then select
the executable relative to this clone's root:

```text
project-materials\exercises\workspaces\m02-reservations\.venv\Scripts\python.exe
```

Open [dev.ipynb](dev.ipynb), choose **Select Kernel** → **Select Another Kernel...**
(if shown) → **Python Environments** → this M02 environment. If it is missing,
select its interpreter path explicitly, run **Developer: Reload Window**, and
reopen the kernel picker. Run this cell to verify the notebook's interpreter:

```python
import sys
print(sys.executable)
```

Expect a path ending in `m02-reservations\.venv\Scripts\python.exe`. The saved
kernel name alone does not establish interpreter selection on a new computer.
Terminal interpreter selection and notebook kernel selection are separate.

Source: [VS Code kernel management](https://code.visualstudio.com/docs/datascience/jupyter-kernel-management).

## Usage

Run terminal commands from `project-materials/exercises/workspaces/m02-reservations/`.

### Run The Current Script

```console
.\.venv\Scripts\python.exe mixed_reservations.py
```

[mixed_reservations.py](mixed_reservations.py) reads the adjacent
[reservations.json](reservations.json), validates the complete list, and prints
the four reservation dictionaries for the currently supplied valid input. It
does not yet calculate or print a room total. If the input violates a validation
rule, the script prints the caught `ValueError` message instead. Its current
error-handling code can exit with status 0 even after printing a validation
failure; inspect the output as well as the process exit status.

### Run Validation Tests

[test_validation.py](test_validation.py) contains four validator exception tests.
Run:

```console
.\.venv\Scripts\python.exe -m pytest -q test_validation.py
```

Expect four collected and passing tests. Pytest startup under Verify Installation
checks tool availability, not passing exercise tests. Do not interpret zero
collected tests as successful verification of the validator.

### Run Validation And Calculation Tests When Available

Create `test_calculation.py` and implement the calculation following
[m02-05-total-minutes-for-room.md](../../tasks/m02-05-total-minutes-for-room.md).
The calculation tests are not supplied with the task. Once created, run:

```console
.\.venv\Scripts\python.exe -m pytest -q test_validation.py test_calculation.py
```

Expect `7 passed` with the four validation tests and three assigned calculation
tests; additional tests may increase the count. These commands may create local
Python/pytest caches. Actual verification evidence is recorded in
[PROGRESS.md](../../../PROGRESS.md).
