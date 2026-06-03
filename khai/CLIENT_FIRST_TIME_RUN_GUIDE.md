# Insider Threat Detection System — Phase 1 Run Guide

**Client:** Khai  
**Project:** Insider Threat Detection System  
**Version:** Phase 1 / 40% Prototype

---

## 1. Requirement

| Item | Required |
|---|---|
| Python | Python 3.9 or above |
| Internet | Needed only for first dependency install |
| OS | Windows / macOS / Linux |
| Project folder | `insider-threat-detection` |

---

## 2. Open Terminal

Go into project folder:

```bash
cd insider-threat-detection
```

---

## 3. Install Dependencies

Run once only:

```bash
python3 -m pip install -r requirements.txt
```

If using Windows:

```bash
python -m pip install -r requirements.txt
```

---

## 4. Start the System

macOS/Linux:

```bash
python3 -m streamlit run app.py
```

Windows:

```bash
python -m streamlit run app.py
```

---

## 5. Open Dashboard

After running the command, the terminal will show a URL like:

```text
http://localhost:8501
```

Open that link in a browser.

---

## 6. Load Sample Data

| Step | Action |
|---|---|
| 1 | Open the sidebar |
| 2 | Click `Load Sample Logs` |
| 3 | Dashboard will show sample log analysis |

Expected values:

| Metric | Expected |
|---|---:|
| Total Users | 16 |
| Total Log Entries | 65 |
| Suspicious Activities Flagged | 16 |

---

## 7. Dashboard Sections

| Tab | Purpose |
|---|---|
| Raw Logs | Shows imported server/firewall-style logs |
| User Activity Summary | Shows per-user behavior summary |
| Suspicious Activity Flags | Shows detected suspicious events |
| Charts | Shows suspicious activity and failed-login charts |

---

## 8. Upload Own CSV

Use the sidebar upload button.

CSV must include these columns:

```text
timestamp
user_id
event_type
login_status
file_access_count
failed_login_count
session_duration_minutes
data_transfer_mb
source_ip
destination
log_source
```

---

## 9. Clear Data

Click:

```text
Clear Data
```

Expected result:

- Dashboard becomes blank.
- No data auto-loads.
- User can upload CSV or click `Load Sample Logs` again.

---

## 10. Important Phase 1 Note

```text
This is a Phase 1 / 40% prototype. It uses rule-based detection only.
Machine learning anomaly detection is not included yet and will be developed in Phase 2.
```

---

## 11. Troubleshooting

| Problem | Fix |
|---|---|
| `streamlit: command not found` | Use `python3 -m streamlit run app.py` |
| `ModuleNotFoundError` | Run `python3 -m pip install -r requirements.txt` again |
| App opens blank | Click `Load Sample Logs` |
| Upload not changing data | Click `Clear Data`, then upload again |
| Wrong folder error | Make sure terminal is inside `insider-threat-detection` |

---

## 12. Stop the App

In terminal:

```bash
Ctrl + C
```
