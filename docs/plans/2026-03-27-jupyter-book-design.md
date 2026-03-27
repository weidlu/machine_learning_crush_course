# Jupyter Book Local Setup Design

**Date:** 2026-03-27

**Goal**

Set up this repository as a local, notebook-first Jupyter Book project managed with `uv`, starting with the Google ML Crash Course taxi linear regression notebook and leaving a clean structure for future chapters.

**Context**

The workspace is currently empty and is not yet a Git repository. The source content the user wants to localize is the Google Colab notebook `linear_regression_taxi.ipynb`. The user confirmed that:

- future content will continue to be added in this repository
- the primary content format will be `.ipynb`
- book builds should not auto-execute notebooks

**Approach Options**

## Option 1: Modern `Jupyter Book 2` project with `uv` at the repository root

Use the repository root as the Python project root, manage dependencies through `uv`, keep notebooks under `notebooks/`, and configure the book through `myst.yml`.

**Pros**

- aligned with the current Jupyter Book documentation
- easy to grow into a multi-chapter notebook collection
- one project root for environment, config, and content
- simple local preview and static build workflow

**Cons**

- configuration differs from older `_config.yml` and `_toc.yml` tutorials

## Option 2: Legacy `Jupyter Book 1` layout

Use the older `_config.yml` and `_toc.yml` structure while still managing dependencies with `uv`.

**Pros**

- familiar if following older blog posts

**Cons**

- more likely to drift from current docs and examples
- not ideal for a fresh project starting now

## Option 3: Plain Jupyter project first, Jupyter Book later

Set up notebooks and an environment now, but postpone book configuration.

**Pros**

- fastest initial setup

**Cons**

- duplicates effort once the book is added
- does not meet the current goal of having a local book scaffold

**Recommended Design**

Use Option 1.

This repository will become a modern `uv`-managed Python project with a notebook-first Jupyter Book site. The root will contain `pyproject.toml`, `uv.lock`, `myst.yml`, and top-level documentation. Notebook chapters will live in `notebooks/`. The initial chapter will be a localized copy of `linear_regression_taxi.ipynb`.

**Repository Structure**

```text
machine_learning_crush_course/
  docs/plans/
  notebooks/
    index.md
    linear_regression_taxi.ipynb
  _build/
  .gitignore
  README.md
  myst.yml
  pyproject.toml
```

**Environment Design**

- use `uv init` to create the project metadata
- keep book tooling and notebook tooling in the main dependency set because both are required for day-to-day use
- add `ipykernel` so the environment can be registered as a notebook kernel locally
- pin only major tool expectations where useful, while allowing `uv.lock` to provide exact reproducibility

**Content Design**

- `notebooks/index.md` becomes the landing page for the book
- `notebooks/linear_regression_taxi.ipynb` is the first real chapter
- future chapters can be added as additional `.ipynb` files under `notebooks/`
- navigation is driven from `myst.yml`

**Build and Execution Model**

- `jupyter book build --html` generates the static site
- notebook execution is disabled during build
- users run notebooks manually in Jupyter when they want fresh outputs

**Verification Strategy**

Because this task is project scaffolding and configuration work rather than a behavior change in an existing application, lightweight smoke verification is more appropriate than classic unit-test TDD:

- `uv sync`
- `uv run jupyter book build --html --strict`
- `uv run jupyter lab --help`

**Notes**

- initialize Git as part of project setup so the repository can grow normally from here
- keep generated output such as `_build/` out of version control
