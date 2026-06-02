# Insider Threat Detection System — Phase 1

A 30–40% prototype of an offline SIEM-style Insider Threat Detection System. Built with Python, Streamlit, and Pandas.

## Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

The dashboard will automatically load `data/sample_logs.csv` on startup.

## Features (Phase 1)

- CSV log file upload or bundled sample dataset
- Data cleaning and preprocessing
- Per-user behavioral feature extraction
- Rule-based suspicious activity flagging with risk levels
- Interactive dashboard with summary cards, tables, and charts

## Rules Applied

- Failed login count >= 5
- Login between 12 AM – 5 AM
- Session duration > 240 min
- File access count > 50
- Data transfer > 500 MB
- Suspicious destination domains

## Project Structure

```
src/
  preprocessing.py       Load & clean CSV logs
  feature_extraction.py  Per-user metrics
  rule_detection.py      Rule-based flagging
app.py                   Streamlit dashboard
data/sample_logs.csv     Sample dataset
```

## Next Phases

- **Phase 2:** ML anomaly detection with Scikit-learn
- **Phase 3:** Wazuh integration & alert module
- **Phase 4:** Final testing, documentation & demo

See `docs/PHASE_1_DOCUMENTATION.md` for full details.
