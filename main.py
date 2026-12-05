
from pathlib import Path

import pandas as pd

from tools.energy_tools import get_peak_usage, get_average_usage


def main():
    # Load real GridPulse electricity data
    data_path = (
        Path(__file__).resolve().parent
        / "data"
        / "gridpulse_hourly.csv"
    )

    energy_data = pd.read_csv(
        data_path,
        parse_dates=["timestamp"]
    ).set_index("timestamp").sort_index()

    print(f"Loaded {len(energy_data):,} hourly readings")

    # Test both tools
    test_date = "2009-01-15"

    peak_result = get_peak_usage(energy_data, test_date)
    average_result = get_average_usage(energy_data, test_date)

    print("\nPeak Usage:")
    print(peak_result)

    print("\nAverage Usage:")
    print(average_result)


if __name__ == "__main__":
    main()
