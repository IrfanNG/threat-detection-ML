import pandas as pd

SUSPICIOUS_DOMAINS = [
    "suspicious-domain.com", "malicious-site.net",
    "unknown-upload.net", "restricted-data-hub.com",
    "external-share.com", "leak-data.ru", "dark-web.tor"
]

HIGH_RISK_REASONS = ["data_transfer_mb > 500", "file_access_count > 50"]
MEDIUM_RISK_REASONS = ["session_duration_minutes > 240", "unusual login time (12AM-5AM)"]
LOW_RISK_REASONS = ["failed_login_count >= 5", "suspicious destination domain"]


def _is_late_night(hour: int) -> bool:
    return 0 <= hour < 5


def flag_suspicious_activities(df: pd.DataFrame) -> pd.DataFrame:
    flags = []

    for _, row in df.iterrows():
        reasons = []
        has_high = False
        has_medium = False
        hour = row["timestamp"].hour

        if row["failed_login_count"] >= 5:
            reasons.append(f"failed_login_count ({row['failed_login_count']}) >= 5")

        if _is_late_night(hour):
            has_medium = True
            reasons.append(f"unusual login time ({row['timestamp'].hour:02d}:00-{row['timestamp'].hour:02d}:59)")

        if row["session_duration_minutes"] > 240:
            has_medium = True
            reasons.append(f"session_duration_minutes ({row['session_duration_minutes']}) > 240")

        if row["file_access_count"] > 50:
            has_high = True
            reasons.append(f"file_access_count ({row['file_access_count']}) > 50")

        if row["data_transfer_mb"] > 500:
            has_high = True
            reasons.append(f"data_transfer_mb ({row['data_transfer_mb']}) > 500")

        dest = str(row.get("destination", "")).lower()
        if any(domain in dest for domain in SUSPICIOUS_DOMAINS):
            reasons.append(f"suspicious destination: {row['destination']}")

        if reasons:
            if has_high:
                risk_level = "High"
            elif has_medium:
                risk_level = "Medium"
            else:
                risk_level = "Low"

            flags.append({
                "user_id": row["user_id"],
                "timestamp": row["timestamp"],
                "event_type": row["event_type"],
                "suspicious_reason": "; ".join(reasons),
                "risk_level": risk_level
            })

    return pd.DataFrame(flags)
