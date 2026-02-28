# Neuro EEG Starter Project

This repo is a lightweight scaffold for Hunter's neuroscience projects. It keeps folders predictable so new analyses can start fast and stay reproducible.

## 1. Project Structure

```
neuro-eeg-starter/
├── data/
│   ├── raw/          # incoming datasets (read-only after copy)
│   └── processed/    # cleaned/epoch data written by scripts
├── notebooks/        # exploratory work, tutorials, checklists
├── scripts/          # reusable Python modules / CLI tools
├── results/
│   └── figures/      # exported plots, reports
├── env/              # notes about environments (not a real venv)
├── docs/             # lab notes, experimental logs
└── .vscode/          # workspace settings / launch configs
```

Keeping raw data isolated mimics studio practice—treat it like untouched stems. Processed outputs live next door so you can rerun pipelines without losing the source files.

## 2. Create and Activate a Virtual Environment

1. Open a terminal in VS Code (``Ctrl+` ``) or macOS Terminal.
2. Change into the project folder:
   ```bash
   cd /Users/hunterwiley/Codex-DevSpace/neuro-eeg-starter
   ```
3. Create a dedicated environment:
   ```bash
   python3 -m venv .venv
   ```
4. Activate it (this tweaks your PATH so `python` points to the project copy):
   ```bash
   source .venv/bin/activate
   ```
5. Upgrade pip (keeps installs smooth):
   ```bash
   python -m pip install --upgrade pip
   ```

Short-cut: run `./scripts/setup_env.sh` to automate steps 3–5 plus package install once the repo exists.

Whenever you open a new terminal, repeat step 4. If the prompt shows `(.venv)` you are good to go.

## 3. Install Core Packages

Start with the scientific Python trio plus EEG tooling. Use the active venv:
```bash
pip install -r requirements.txt
```
`requirements.txt` already lists baseline versions; update it once new dependencies stick.

## 4. First Notebook Checklist

1. Launch JupyterLab so notebooks sit inside the project:
   ```bash
   jupyter lab
   ```
2. Create `notebooks/01_data_peek.ipynb`.
3. In the first cell, verify imports:
   ```python
   import numpy as np
   import mne
   print("Ready to analyze!")
   ```
4. Add a markdown cell outlining goals (e.g., "Load sample EEG, band-pass 1–40 Hz, plot power spectrum").

## 5. Git + Reproducibility

- Initialize git later with `git init` once you're ready to version control.
- Add `data/raw/` to `.gitignore` so large or proprietary datasets stay local.
- Document every preprocessing move (filters, artifacts) in `docs/` or notebook markdown, similar to session notes in Ableton.

## 6. Next Steps

- Populate `requirements.txt` after the first working environment.
- Create template scripts inside `scripts/` (e.g., `preprocess.py` with CLI options) so workflows can be triggered from the terminal.
- Add VS Code launch configs under `.vscode/` for running notebooks or scripts with the project interpreter.

With this foundation in place we can move to Phase 1: downloading a public EEG sample dataset and writing a minimal preprocessing pipeline.
