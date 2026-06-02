import pandas as pd


def extract_user_features(df: pd.DataFrame) -> pd.DataFrame:
    features = df.groupby("user_id").agg(
        total_login_count=("event_type", lambda x: (x == "login").sum()),
        failed_login_count=("failed_login_count", "sum"),
        average_session_duration=("session_duration_minutes", "mean"),
        total_file_access_count=("file_access_count", "sum"),
        total_data_transfer_mb=("data_transfer_mb", "sum"),
        total_events=("event_type", "count"),
    ).reset_index()

    features["average_session_duration"] = features["average_session_duration"].round(1)

    late_night = df[
        (df["event_type"] == "login")
        & (df["timestamp"].dt.hour >= 0) & (df["timestamp"].dt.hour < 5)
    ].groupby("user_id").size().reset_index(name="unusual_login_time_count")

    features = features.merge(late_night, on="user_id", how="left")
    features["unusual_login_time_count"] = features["unusual_login_time_count"].fillna(0).astype(int)

    return features
