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

## Use notebooks in PyCharm

PyCharm can open and run `.ipynb` files, but it still needs a Jupyter Server in the background.

Use one fixed local server instead of letting PyCharm create ad-hoc local servers.

### 1. Set the project interpreter

In PyCharm, set the project interpreter to:

```text
D:\work\project\machine_learning_crush_course\.venv\Scripts\python.exe
```

### 2. Stop old local Jupyter servers

If you previously clicked the green run button and PyCharm created its own local server, stop it first:

```bash
uv run jupyter server stop 8888 -y
uv run jupyter server stop 8889 -y
```

If one of the ports is not running, that command can be ignored.

### 3. Start one fixed local Jupyter Server

From the repository root, run:

```bash
uv run jupyter lab --ServerApp.port=8888 --ServerApp.token=mlcc-local
```

Keep this terminal open while using notebooks in PyCharm.

### 4. Connect PyCharm to that server

In PyCharm:

1. Open a notebook.
2. Open the Jupyter server selector.
3. Choose an existing server instead of a managed local server.
4. Enter:

```text
http://localhost:8888/?token=mlcc-local
```

### 5. If PyCharm still shows an authentication error

Delete the old `localhost:8889` Jupyter connection in PyCharm and reconnect using the fixed `8888` URL above.

Reason: PyCharm's auto-created server can cache a bad auth state. Reusing one fixed server avoids that path.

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
