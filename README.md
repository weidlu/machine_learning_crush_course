# Machine Learning Crush Course

This repository is a local, notebook-first Jupyter Book workspace managed with `uv`.

It starts with the Google ML Crash Course taxi linear regression notebook and is structured so more notebook chapters can be added over time.

## Requirements

- Python 3.12+
- `uv`

## First-time setup

```bash
uv sync
```

## Open the notebooks locally

```bash
uv run jupyter lab
```

If you want to register this environment as a named Jupyter kernel:

```bash
uv run python -m ipykernel install --user --name machine-learning-crush-course
```

## Build the book

Build the static site without executing notebooks:

```bash
uv run jupyter book build --html
```

The generated site will be written to `_build/html/`.

If you want link checking and stricter validation during a final pass:

```bash
uv run jupyter book build --html --strict
```

## Add a new chapter

1. Add a new `.ipynb` file under `notebooks/`.
2. Run `uv run jupyter book init --write-toc` to refresh `myst.yml`.
3. Optionally adjust titles in `myst.yml`.
4. Rebuild the book with `uv run jupyter book build --html`.
