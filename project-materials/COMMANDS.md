# Command Reference

A reusable quick reference for Python and Git. Commands are examples, not a
sequence to run from top to bottom. Use the tools and versions required by the
project you are working on.

Examples such as `script.py`, `package.module`, `tests/test_example.py`,
`file.txt`, `PACKAGE`, and `VERSION` are placeholders. Replace them with real
names before running a command. Example directories and requirements files
must exist; their names do not prescribe a repository layout.

Unless labelled otherwise, commands work in PowerShell, CMD, and Bash with
`python` pointing to the intended environment. On macOS/Linux, the base
interpreter may be named `python3`; use it when creating the environment.

## Table Of Contents

- [Navigation](#navigation)
- [Python Interpreter](#python-interpreter)
- [Virtual Environments](#virtual-environments)
- [Scripts And Modules](#scripts-and-modules)
- [Packages And Test Tools](#packages-and-test-tools)
- [Tests](#tests)
- [Notebooks](#notebooks)
- [Git Inspection](#git-inspection)
- [Git Staging](#git-staging)

## Navigation

These commands change the terminal's working directory, not the files' location.
Relative paths are resolved from that working directory.

| Shell | Command | Purpose |
| --- | --- | --- |
| PowerShell | `Get-Location` | Show the working directory. |
| PowerShell | `Set-Location 'path/to/repo'` | Enter a directory; replace the example path. |
| CMD | `cd` | Show the working directory. |
| CMD | `cd /d "C:\path\to\repo"` | Enter a directory, switching drives if needed; replace the example path. |
| Bash | `pwd` | Show the working directory. |
| Bash | `cd 'path/to/repo'` | Enter a directory; replace the example path. |
| All three | `cd ..` | Move to the parent directory. |

## Python Interpreter

**Where:** any directory. These commands display information without installing
packages or running project code.

| Command | Purpose |
| --- | --- |
| `python --version` | Show the selected Python version. |
| `python -c "import sys; print(sys.executable)"` | Show the interpreter's executable path. |
| `python -m pip --version` | Show pip's version and installation path. |

Confirm that executable and pip paths belong to the intended environment.
Different environments can use the same Python version. `python -m TOOL` runs
that module through the selected interpreter.

With Python Install Manager installed on Windows, use `pymanager list` to
inspect installed runtimes, `pymanager install VERSION` to install a required
runtime, and `pymanager exec -V:VERSION --version` to check that runtime.
Replace `VERSION` with the project's required Python version; installation
may download files.

## Virtual Environments

**Where:** the directory that should contain `.venv`.
**Prerequisite:** the required Python interpreter is installed and selected.

```console
python -m venv .venv
```

Creates local environment files. Use an unused destination for a fresh
environment; inspect an existing directory before reusing it. The directory
name is a choice: substitute another unused name for an independent reproduction
check. Keep source files outside the environment and generated environment
files out of version control.

On Windows, an explicit runtime can also be selected during creation with
`pymanager exec -V:VERSION -m venv .venv` when Python Install Manager is installed.

### Activation And Direct Execution

Activation changes command lookup in the current terminal.

| Shell | Activate an existing environment |
| --- | --- |
| PowerShell | `.\.venv\Scripts\Activate.ps1` |
| CMD | `.venv\Scripts\activate.bat` |
| Bash on macOS/Linux | `source .venv/bin/activate` |

After activation, use `python` for the environment's interpreter and `deactivate`
to leave it. Editor interpreter selection is separate from terminal activation.

Activation is optional. From the directory containing `.venv`, invoke its
interpreter directly; this also works if PowerShell blocks activation scripts.

| Platform | Example without activation |
| --- | --- |
| Windows, PowerShell or CMD | `.\.venv\Scripts\python.exe script.py` |
| macOS/Linux, Bash | `./.venv/bin/python script.py` |

The same executable prefix works with `--version`, `-c`, and `-m` commands below.

## Scripts And Modules

**Where:** a directory from which the file path resolves or the package is
importable. Use the intended environment.

| Command | Purpose |
| --- | --- |
| `python script.py` | Execute a Python file in the working directory. |
| `python path/to/script.py` | Execute a file at a relative path. Quote paths containing spaces. |
| `python -m package.module` | Execute an importable module; omit the `.py` extension. |

Running a script does not change the working directory to the script's folder.
Program arguments follow the script or module name; their meaning is defined
by that program. Execution may read or write files and perform other actions
implemented by the program.

To inspect the process exit code, run the appropriate command immediately after
execution: `$LASTEXITCODE` in PowerShell, `echo %ERRORLEVEL%` in CMD, or `echo $?`
in Bash. A zero code means the program reported success; check its output too.

## Packages And Test Tools

**Where:** any directory for inspection; the directory containing the named
requirements file for the relative install command. Use the intended environment.

| Command | Purpose And Effect |
| --- | --- |
| `python -m pip --version` | Inspect pip's version and installation path. |
| `python -m pip install -r requirements-dev.txt` | Install from an existing requirements file; substitute its actual name/path. |
| `python -m pip install PACKAGE==VERSION` | Install a specified package version; replace both placeholders. |
| `python -m pip check` | Check installed dependency compatibility. Success reports `No broken requirements found.` |
| `python -m pip freeze` | Display installed packages in requirements format without writing a file. |
| `python -m pytest --version` | Check pytest availability and version without running tests. |

Install commands change the selected environment and may download packages.
Use the project's dependency declarations and required versions. Compare freeze
output with recorded requirements before editing them; freeze is an installed
package inventory and omits some bootstrap tools by default. Record Python and
pip versions separately when documenting an environment. Compatible dependencies
and successful tool startup do not establish passing tests.

## Tests

**Where:** normally the project or test-configuration root. Explicit test paths
are relative to the working directory. Pytest must be installed in the selected
environment for the pytest commands.

| Command | Purpose |
| --- | --- |
| `python -m pytest` | Discover and run tests using the applicable configuration. |
| `python -m pytest -q` | Run with compact output. |
| `python -m pytest -v` | Show individual test names and results. |
| `python -m pytest tests/test_example.py` | Run one test file. |
| `python -m pytest tests/test_one.py tests/test_two.py` | Run multiple named test files. |
| `python -m pytest tests/test_example.py::test_example` | Run one named test function. |
| `python -m pytest -k "example"` | Select tests by a name expression. |
| `python -m pytest -x` | Stop at the first failure. |
| `python -m unittest discover -s tests` | Discover and run unittest tests using the standard library. |

Read the collected-test count and final summary. In pytest's compact progress
output, `.` means passed, `F` means failed, and `E` means an error. Zero collected
tests do not verify behavior. A passing run covers only the cases that ran.
Tests and their imports execute code and may write caches or other files.

### Test Discovery And Configuration

```console
python -m pytest --collect-only -o addopts=
```

Shows discovery and the startup header without running test bodies. Collection
imports modules, so their top-level code still executes. `-o addopts=` clears
configured extra options for this invocation without editing configuration.
Inspect the configuration path and collected tests; collection is not a test run.
In pytest configuration, `testpaths` supplies default search locations and
`addopts` supplies extra command-line options.

## Notebooks

Select the intended Python interpreter in the editor and select that environment
separately in the notebook's kernel picker. The environment needs notebook kernel
support, such as `ipykernel`, installed through the project's dependencies.

Run this cell to inspect the interpreter executing the notebook:

```python
import sys
print(sys.executable)
```

The path should belong to the intended environment. A matching environment name
or Python version alone does not establish that the correct kernel was selected.

## Git Inspection

**Where:** the repository root for the relative paths below. These commands
inspect local state without staging, committing, or contacting a remote.

| Command | Purpose |
| --- | --- |
| `git status --short` | Show changed and untracked paths; ignored files are normally omitted. |
| `git status --short --untracked-files=all` | List individual untracked files. |
| `git diff` | Show unstaged changes to tracked files. |
| `git diff -- file.txt` | Restrict the unstaged diff to a named file. |
| `git diff --staged` | Show changes staged for the next commit. |
| `git diff --check` | Check the unstaged patch for whitespace errors. |
| `git check-ignore -v -- .venv/` | Show the ignore rule matching the example directory. |
| `git ls-files -- .venv/` | List tracked files under the example directory. |

In short status, `??` means untracked, ` M` means modified but unstaged, and
`M ` means staged modification. Ordinary `git diff` does not display untracked
file contents; open those files separately. In a patch, `+` and `-` mark added
and removed content, while `@@` introduces a changed range. Press `q` to exit
the default pager.

Ignore rules do not stop tracking files already in Git. By default,
`git check-ignore` skips tracked files; inspect tracking with `git ls-files`.
Whitespace checks do not establish code correctness.

## Git Staging

**Where:** the repository root for the relative paths below. These commands
change the index, which holds content prepared for a commit.

| Command | Purpose And Effect |
| --- | --- |
| `git add -- file.txt` | Stage the named file's changes. |
| `git add --all` | Stage additions, modifications, and deletions across the repository. Equivalent to `git add -A`. |

Ignore rules normally exclude untracked files from staging; tracked changes
still stage even when their paths match an ignore rule. Staging does not create
a commit. Review with `git diff --staged`; later edits need staging again.
`git add all` treats `all` as a path, not the option for all changes.
