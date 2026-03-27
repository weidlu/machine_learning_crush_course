# Jupyter Book Setup Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Initialize this repository as a local, notebook-first Jupyter Book project managed by `uv`, with the Google taxi linear regression notebook as the first chapter.

**Architecture:** The repository root will be both the Python project root and the Jupyter Book root. Core project metadata lives in `pyproject.toml`, book configuration lives in `myst.yml`, and notebook content lives in `notebooks/`. Builds will render existing notebook outputs without auto-executing notebooks.

**Tech Stack:** Python 3.12, `uv`, Jupyter Book 2, JupyterLab, ipykernel, pandas, numpy, matplotlib, plotly, keras, tensorflow, `google-ml-edu`

---

### Task 1: Create project metadata and repository basics

**Files:**
- Create: `D:/work/project/machine_learning_crush_course/.gitignore`
- Create: `D:/work/project/machine_learning_crush_course/README.md`
- Create: `D:/work/project/machine_learning_crush_course/pyproject.toml`

**Step 1: Initialize Git**

Run: `git init`
Expected: repository is initialized in `D:/work/project/machine_learning_crush_course/.git/`

**Step 2: Create the Python project metadata**

Write `pyproject.toml` with:
- package name for this repository
- Python requirement of `>=3.12`
- dependencies for book building and notebook work

**Step 3: Add ignore rules**

Write `.gitignore` to exclude `.venv/`, `_build/`, notebook checkpoints, and common Python cache files.

**Step 4: Add a repository README**

Write `README.md` with local setup, Jupyter usage, and build commands.

**Step 5: Verify project metadata exists**

Run: `test -f pyproject.toml && test -f README.md && test -f .gitignore`
Expected: command exits successfully

### Task 2: Add Jupyter Book configuration and starter content

**Files:**
- Create: `D:/work/project/machine_learning_crush_course/myst.yml`
- Create: `D:/work/project/machine_learning_crush_course/notebooks/index.md`
- Create: `D:/work/project/machine_learning_crush_course/notebooks/linear_regression_taxi.ipynb`

**Step 1: Configure the book**

Write `myst.yml` with:
- site title and author metadata
- root document pointing to `notebooks/index`
- chapter navigation including the taxi notebook
- notebook execution disabled during build

**Step 2: Add a landing page**

Write `notebooks/index.md` with a short intro and navigation context for future chapters.

**Step 3: Add the first notebook chapter**

Download the source notebook from the Google `eng-edu` repository and save it as `notebooks/linear_regression_taxi.ipynb`.

**Step 4: Verify content files exist**

Run: `test -f myst.yml && test -f notebooks/index.md && test -f notebooks/linear_regression_taxi.ipynb`
Expected: command exits successfully

### Task 3: Sync the `uv` environment and verify commands

**Files:**
- Modify: `D:/work/project/machine_learning_crush_course/uv.lock`

**Step 1: Resolve and install dependencies**

Run: `uv sync`
Expected: `.venv/` is created and dependencies install successfully

**Step 2: Verify the notebook tooling**

Run: `uv run jupyter lab --help`
Expected: help text prints without import or command errors

**Step 3: Verify the static book build**

Run: `uv run jupyter book build --html --strict`
Expected: `_build/html/index.html` is generated successfully

**Step 4: Record reproducibility**

Confirm `uv.lock` exists and reflects the resolved environment.

### Task 4: Commit the initialized scaffold

**Files:**
- Commit: all project files created above except generated build output

**Step 1: Review repository status**

Run: `git status --short`
Expected: only intentional scaffold files are staged or unstaged

**Step 2: Commit the setup**

Run: `git add . && git commit -m "chore: initialize uv-managed jupyter book scaffold"`
Expected: one clean initial commit describing the local setup
