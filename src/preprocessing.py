import pandas as pd

EXPECTED_COLUMNS = [
    "timestamp", "user_id", "event_type", "login_status",
    "file_access_count", "failed_login_count", "session_duration_minutes",
    "data_transfer_mb", "source_ip", "destination", "log_source"
]


def load_logs(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath)
    assert all(c in df.columns for c in EXPECTED_COLUMNS), "Missing required columns"
    return df


def load_logs_from_upload(uploaded_file) -> pd.DataFrame:
    df = pd.read_csv(uploaded_file)
    assert all(c in df.columns for c in EXPECTED_COLUMNS), "Missing required columns"
    return df


def clean_logs(df: pd.DataFrame) -> pd.DataFrame:
    clean = df.copy()
    clean["timestamp"] = pd.to_datetime(clean["timestamp"], errors="coerce")
    clean = clean.dropna(subset=["timestamp"])
    clean = clean.sort_values("timestamp").reset_index(drop=True)
    numeric_cols = ["file_access_count", "failed_login_count",
                    "session_duration_minutes", "data_transfer_mb"]
    for col in numeric_cols:
        clean[col] = pd.to_numeric(clean[col], errors="coerce").fillna(0).astype(int)
    return clean
