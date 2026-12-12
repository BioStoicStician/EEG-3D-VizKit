# EEG-3D-VizKit — 3D Multi-Channel EEG Surface Visualizer & Overshoot Auditor

[![License: MIT](https://img.shields.io/badge/License-MIT-teal.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)

**EEG-3D-VizKit** is an object-oriented Python CLI and library for batch 3D spatiotemporal surface plotting (`Channel × Time × Amplitude`) and high-amplitude overshoot artifact auditing of hierarchical `.mat` multi-channel EEG datasets (such as the SEED emotion EEG corpus).

> **Free to Use:** Released under the [MIT License](LICENSE) — free to use, modify, and distribute.

---

## Architecture (4-Tier OOP Hierarchy)

```text
Dataset_Analysis_Class   → Iterates subjects & writes dataset-level overshoot_summary.csv
  └── Subject_Class      → Iterates condition folders (e.g. Negative / Neutral / Positive)
        └── Dir_Class    → Lists .mat trials & writes per-condition overshoot_count.txt
              └── Mat_File → Loads .mat matrix, builds time axis, renders 3D surface PNG
```

## Installation

```bash
pip install -e .
```

## Usage

**Render 3D EEG surface plots:**
```bash
eeg3dvizkit visualize -i /path/to/SEED_Dataset -o /path/to/EEG_3D_Plots --fs 200 --dpi 300
```

**Audit amplitude overshoot artifacts (> 1500 uV):**
```bash
eeg3dvizkit audit -i /path/to/SEED_Dataset -o /path/to/EEG_Audit --threshold 1500
```

**Run both visualization and auditing:**
```bash
eeg3dvizkit all -i /path/to/SEED_Dataset -o /path/to/EEG_Output --mat-key ch --cmap cividis
```

## Associated Publication

This visualization and overshoot-auditing toolkit was used in the following peer-reviewed study:

- **Emotional State Classification from MUSIC-Based Features of Multichannel EEG Signals**, *Bioengineering* 10(1), 99 (2023) — [MDPI Article](https://www.mdpi.com/2306-5354/10/1/99)

## License

MIT License — free to use, modify, and redistribute. See [LICENSE](LICENSE).
