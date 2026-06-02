# Phase 1 Documentation — Insider Threat Detection System

## Overview

Phase 1 delivers a 30–40% working prototype of an offline Insider Threat Detection System. It reads server/firewall-style log files, preprocesses and structures the data, extracts per-user behavioral features, and flags suspicious activity using simple rule-based logic. The system is built entirely in Python with a Streamlit dashboard for interactive visualization.

## What Phase 1 Does

- **Log Ingestion** — Load CSV log files (upload or use bundled sample)
- **Data Cleaning** — Parse timestamps, validate columns, fill missing numeric values
- **Feature Extraction** — Compute per-user metrics (login counts, session duration, file access, data transfer)
- **Rule-Based Flagging** — Detect suspicious events using predefined thresholds
- **Dashboard** — Interactive Streamlit UI with summary cards, data tables, and charts

## Completed Features

| Feature | Status |
|---------|--------|
| CSV log file upload | Done |
| Sample dataset loader | Done |
| Timestamp parsing & cleaning | Done |
| User activity feature extraction | Done |
| Rule-based suspicious activity detection | Done |
| Summary metric cards (4 KPIs) | Done |
| Raw log table viewer | Done |
| User activity summary table | Done |
| Suspicious flags table with risk levels | Done |
| Bar charts (suspicious by user, failed logins by user) | Done |
| Risk level breakdown (Low / Medium / High) | Done |

## Suspicious Activity Rules

The following rules flag an event as suspicious. Risk level is assigned based on severity:

| Rule | Threshold | Risk Level |
|------|-----------|------------|
| Failed login count | >= 5 attempts | Low |
| Login time | Between 12:00 AM and 5:00 AM | Medium |
| Session duration | > 240 minutes | Medium |
| File access count | > 50 files | High |
| Data transfer | > 500 MB | High |
| Destination domain | Contains suspicious domain pattern | Low |

**Suspicious domains monitored:**
- `suspicious-domain.com`
- `malicious-site.net`
- `unknown-upload.net`
- `restricted-data-hub.com`
- `external-share.com`
- `leak-data.ru`
- `dark-web.tor`

### Risk Level Assignment

- **High** — triggered by data transfer > 500MB or file access > 50
- **Medium** — triggered by unusual login hour or long session duration
- **Low** — triggered by failed logins >= 5 or suspicious domain destination

## What Is NOT Included (Phase 1 Scope)

- Machine learning models (Scikit-learn, Isolation Forest, etc.)
- Real-time log monitoring or Wazuh integration
- Database backend (PostgreSQL, SQLite, etc.)
- User authentication or login system
- Email/alert notifications
- Network traffic capture (PCAP parsing)
- Historical trend analysis or anomaly scoring

## Next Phases

### Phase 2 — Machine Learning Anomaly Detection
- Implement Scikit-learn unsupervised models (Isolation Forest, One-Class SVM)
- Feature scaling and dimensionality reduction (PCA)
- Anomaly scoring and threshold tuning
- Compare ML flags vs rule-based flags

### Phase 3 — Wazuh / Firewall Integration & Alert Module
- Wazuh REST API integration for live log ingestion
- Real-time log streaming and processing
- Alert generation (email, webhook, Slack)
- Dashboard notification panel

### Phase 4 — Final System, Testing & Demo
- Comprehensive unit testing and edge case handling
- Performance optimization for larger datasets
- User acceptance testing
- Final documentation and demonstration walkthrough

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Project Structure

```
insider-threat-detection/
├── app.py                      # Streamlit dashboard
├── requirements.txt            # Python dependencies
├── data/
│   └── sample_logs.csv         # Sample log dataset (50+ rows)
├── src/
│   ├── preprocessing.py        # Load & clean log data
│   ├── feature_extraction.py   # Per-user feature computation
│   └── rule_detection.py       # Rule-based suspicious flagging
├── docs/
│   └── PHASE_1_DOCUMENTATION.md
└── README.md
```
