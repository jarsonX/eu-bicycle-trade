# Development Setup

Recreate this workspace's local Python environment after cloning or downloading
the repository on another Windows computer, then run the example and tests.
This procedure does not require another workspace's environment or setup notes.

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
  Microsoft Jupyter extension for notebook work.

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

From the repository root, navigate to the exercise directory.

PowerShell:

```powershell
Set-Location 'project-materials/exercises/workspaces/m01-reservations'
```

Command Prompt (CMD):

```bat
cd project-materials\exercises\workspaces\m01-reservations
```

Run each command separately and stop if a command fails. On a fresh clone,
`.venv` is absent. If one already exists, inspect which computer/interpreter it
belongs to before proceeding; do not overwrite or reuse a copied environment.

Create this workspace's virtual environment:

```console
pymanager exec -V:3.15.2 -m venv .venv
```

Install pip 26.3 and the pinned dependencies:

```console
.\.venv\Scripts\python.exe -m pip install pip==26.3
```

```console
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

All commands above run from `project-materials/exercises/workspaces/m01-reservations/`.
Using the environment's executable directly works in PowerShell and CMD without
activation. Keep source files and tests outside `.venv`.
Only this workspace's environment is the target of the pip commands. Installing
requirements also installs notebook support; no global package installation or
copy of another environment is needed. `.venv-repro` is an optional additional
M01 reproduction check and is not required for normal work on a new computer.

## Verify Installation

Run from the exercise directory:

```console
.\.venv\Scripts\python.exe -c "import sys; print(sys.executable)"
```

The interpreter path should end with `m01-reservations\.venv\Scripts\python.exe`.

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
| pip | 26.3 |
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
does not replace the example/test checks below.

## Visual Studio Code

Open the cloned repository folder. Press `Ctrl+Shift+P`, run **Python: Select
Interpreter**, choose **Enter interpreter path...** and **Find...**, then select
the executable relative to this clone's root:

```text
project-materials\exercises\workspaces\m01-reservations\.venv\Scripts\python.exe
```

For notebook work, open your notebook and choose **Select Kernel** → **Select
Another Kernel...** (if shown) → **Python Environments** → this M01 environment.
If it is missing, select its interpreter path explicitly, run **Developer:
Reload Window**, and reopen the kernel picker. Verify the notebook's interpreter
by running this cell:

```python
import sys
print(sys.executable)
```

Expect a path ending in `m01-reservations\.venv\Scripts\python.exe`. Terminal
interpreter selection and notebook kernel selection are separate. No saved
notebook is required to run this workspace's Python script and tests.

Source: [VS Code kernel management](https://code.visualstudio.com/docs/datascience/jupyter-kernel-management).

## Usage

Run all commands below from `project-materials/exercises/workspaces/m01-reservations/`.
They use the environment's interpreter directly and do not require activation.

### Run The Example

```console
.\.venv\Scripts\python.exe reservations.py
```

The example in [reservations.py](reservations.py) prints the total booked
minutes for room `B` in the bundled sample data:

```text
50
```

### Run The Tests

```console
.\.venv\Scripts\python.exe -m pytest
```

The defaults in [pytest.ini](pytest.ini) search for tests from the exercise
directory and enable compact output. No test-file argument or `-q` is needed.

Expected summary: `3 passed`. The tests in
[test_reservations.py](test_reservations.py) cover summing the selected room's
reservations while excluding another room, an absent room, and an empty list.
Elapsed time can vary. A result reporting zero collected tests does not verify
these cases.
