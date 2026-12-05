import pandas as pd


def get_daily_data(data: pd.DataFrame, date: str) -> pd.DataFrame:
    """Retrieve valid hourly electricity readings for a given date."""
    requested_date = pd.Timestamp(date).date()

    daily_data = data.loc[
        data.index.date == requested_date
    ]

    return daily_data.dropna(subset=["target_kw"])


def get_peak_usage(data: pd.DataFrame, date: str) -> dict:
    """Find the highest hourly electricity demand for a given date."""
    daily_data = get_daily_data(data, date)

    if daily_data.empty:
        return {
            "date": date,
            "error": "No electricity readings available"
        }

    peak_time = daily_data["target_kw"].idxmax()
    peak_kw = daily_data.loc[peak_time, "target_kw"]

    return {
        "date": date,
        "peak_hour": peak_time.isoformat(),
        "peak_kw": round(float(peak_kw), 3)
    }


def get_average_usage(data: pd.DataFrame, date: str) -> dict:
    """Calculate average hourly electricity demand for a given date."""
    daily_data = get_daily_data(data, date)

    if daily_data.empty:
        return {
            "date": date,
            "error": "No electricity readings available"
        }

    average_kw = daily_data["target_kw"].mean()

    return {
        "date": date,
        "average_kw": round(float(average_kw), 3),
        "hours_observed": len(daily_data)
    }