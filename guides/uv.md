# uv: Python projects without the global-install wall

For someone new to Python projects. This repo uses [uv](https://docs.astral.sh/uv/), so this page explains what it replaces, why it exists, and how to read the install instructions you will meet in other projects.

## The problem: the install command that gets rejected

Open almost any Python project and the README says something like:

```bash
pip install some-library
```

On Ubuntu, Linux Mint, Debian and several other systems, running that gives you this instead (abridged; the wording varies by distro):

```
error: externally-managed-environment

x This environment is externally managed
`-> To install Python packages system-wide, try apt install python3-xyz...
    If you wish to install a non-Debian-packaged Python package,
    create a virtual environment using python3 -m venv path/to/venv.
...
hint: See PEP 668 for the detailed specification.
```

What is going on:

- The operating system ships its own Python and uses it for its own tools. If `pip` installs packages into that Python, it can overwrite files the system package manager (`apt`) relies on.
- [PEP 668](https://peps.python.org/pep-0668/) lets distros mark their Python as "externally managed", so `pip` refuses to install globally.
- READMEs rarely mention this because their authors work inside virtual environments already, or on macOS and Windows, or on older systems that allowed it. The install line assumes an environment you don't have yet. It is an obstacle the project never tells you about.

The error message suggests three exits, and two are traps:

| Exit | Verdict |
|---|---|
| `apt install python3-foo` | Works for popular packages, but the version is old and many newer libraries (LangChain, for example) aren't packaged |
| `pip install --break-system-packages` (or `sudo pip`) | Does what it says: risks breaking your system tools. Avoid |
| Create a virtual environment first | The right answer, and what the rest of this page makes easy |

Even where global installs work, they have a second problem: two projects that need different versions of the same library will fight over one shared copy, and nothing records what you installed.

## The old ways

Managing a Python project used to mean stitching together several tools:

| Tool | Job | The catch |
|---|---|---|
| `pip` | Install packages | Installs globally unless you are inside a virtual environment |
| `venv` / `virtualenv` | Isolated environment per project | You must create it, remember to activate it, and recreate it on every machine |
| `requirements.txt` | List of packages | Plain list; exact versions of sub-dependencies aren't recorded unless you pin by hand |
| `pip-tools` | Compile pinned requirements | One more tool to install and learn |
| `pyenv` | Install different Python versions | Compiles Python from source (slow); needs build dependencies and shell setup |
| `pipx` | Install command-line apps in their own environments | A separate tool again |
| `pipenv` / `poetry` | Project and lock file management | Each has its own config format and is slower |
| `conda` | Environments and packages | A separate ecosystem, heavy for plain Python work |

The classic workflow looked like this, and every step is something to forget:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python script.py
deactivate
```

## uv in one idea

uv is one fast tool, written in Rust by Astral, that replaces most of that table: `pip`, `venv`, `pip-tools`, `pipx`, `pyenv`-style Python installs, and project locking.

Your project state lives in two files:

- **`pyproject.toml`**: what you asked for (your dependencies and Python version range)
- **`uv.lock`**: exactly what you got (every package and sub-dependency, pinned)

The environment itself (`.venv`) is disposable. Delete it and `uv sync` rebuilds it from the lock file. You never activate anything, because `uv run` uses the project's environment for you.

| Old way | uv |
|---|---|
| `python3 -m venv .venv` and `source .venv/bin/activate` | Automatic: `uv sync` or `uv run` |
| `pip install foo` | `uv add foo` |
| `pip uninstall foo` | `uv remove foo` |
| `pip install -r requirements.txt` | `uv sync` (project with a `pyproject.toml`), or `uv pip install -r requirements.txt` |
| `pip freeze > requirements.txt` | `uv.lock` is kept automatically; `uv export --format requirements-txt` if you need the old format |
| `pip-compile` | `uv lock` |
| `pyenv install 3.12` | `uv python install 3.12` |
| pin a Python version | `uv python pin 3.12` (writes `.python-version`) |
| `pipx install tool` | `uv tool install tool` |
| run a tool once | `uvx tool` |
| `python script.py` | `uv run script.py` |

## Install uv

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

This installs uv into `~/.local/bin`. Open a new terminal and check it:

```bash
uv --version
```

If you would rather read a script before running it, download the installer first and open it. Do not use a global `pip install uv`: that is the same wall this page is about.

## Translating a README's install command

When a project's instructions don't work on your machine, find the line below that matches what you are trying to do:

| README says | You are... | Do this instead |
|---|---|---|
| `pip install foo` | Using it as a library in your own project | `uv add foo` |
| `pip install foo` | Installing a command-line tool | `uv tool install foo`, or `uvx foo` to run it once |
| `pip install -r requirements.txt` | Running someone else's project | `uv venv` then `uv pip install -r requirements.txt` |
| `pip install -e .` or `pip install .` | Working from a clone of a project | `uv sync` |
| `python app.py` | Running a script | `uv run app.py` |
| `python -m venv .venv` plus activate | Setting up an environment | Skip it; uv creates and uses one for you |
| `sudo pip install` or `--break-system-packages` | Anything | Don't. Use one of the rows above |

When a project has a `pyproject.toml`, `uv sync` is usually all you need. When it only has `requirements.txt`, the `uv venv` route works.

## Start a project from scratch

```bash
uv init my-project      # pyproject.toml, .python-version, main.py, .gitignore, and a git repo
cd my-project
uv add langchain        # installs it and records it in pyproject.toml and uv.lock
uv run python main.py
```

Commit `pyproject.toml`, `uv.lock` and `.python-version`. Don't commit `.venv`; the generated `.gitignore` already leaves it out.

## Using uv in this repo

```bash
git clone https://github.com/wikibagel/LCAE-study-guide
cd LCAE-study-guide
uv sync                                 # creates .venv and uv.lock from pyproject.toml
uv run python labs/week1_build.py
```

This ties into the git track. The first `uv sync` creates `uv.lock`, which is a good first real commit. Make a branch, commit the lock file with a message like "Add uv.lock from first sync", and open a pull request for it, following the [SDLC git workflow guide](sdlc-git-workflow.md). After that, `uv add somepackage` changes `pyproject.toml` and `uv.lock` together, so they belong in the same commit.

## Gotchas

- **Use `uv add`, not `pip install`, inside a uv project.** A package installed with plain `pip` isn't recorded in `pyproject.toml` or `uv.lock`, and `uv sync` will remove it.
- **`uv pip` is a compatibility mode.** It behaves like `pip` and does not update `pyproject.toml`. It is handy for old projects with only a `requirements.txt`.
- **Python versions come with it.** If your project needs a Python version you don't have, uv downloads one into its own folder. No `sudo` and no system changes.
- **You can still activate if you want.** `source .venv/bin/activate` works, and then plain `python` uses the project environment. You just don't have to.
- **`uv run` keeps things in sync.** It checks the lock file and environment before running, so a teammate's new dependency appears the next time you run.
