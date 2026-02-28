# Roadmap

## Phase 1 – Familiarize with Tools
- [x] Install environment via `scripts/setup_env.sh`
- [x] Download MNE sample EEG dataset into `data/raw/`
- [x] Notebook: load dataset, inspect metadata, plot raw time series

## Phase 2 – Preprocessing Building Blocks
- [x] Write `scripts/preprocess.py` to band-pass (1–40 Hz) and save cleaned FIF files
- [x] Notebook: mark bad channels, run ICA for blink artifacts, compare before/after overlays
- [ ] Document filter settings + rationales in `docs/2024-EEG-journal.md`

## Phase 3 – Feature Extraction + ML
- [ ] Compute ERPs and power spectra, export plots to `results/figures/`
- [ ] Build scikit-learn baseline (e.g., logistic regression) with train/test split
- [ ] Track metrics (accuracy, confusion matrix) and model decisions in `docs/`

## Phase 4 – Neurofeedback Prototype
- [ ] Design a small script that maps alpha power to a synth parameter
- [ ] Create audio/visual feedback loop with safe smoothing + latency logging
- [ ] Write reflection notes on usability + next iteration