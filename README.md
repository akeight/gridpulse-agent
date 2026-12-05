# GridPulse Agent

An AI-powered electricity analysis assistant built with Python, pandas, and the OpenAI Responses API. GridPulse Agent uses **function calling** to answer natural-language questions about historical household electricity demand using real observations—not model-generated measurements.

This is an early-stage learning and engineering project. The current agent analyzes historical data; **forecasting, anomaly detection, and automated monitoring are planned, not yet implemented**.

## Current capabilities

- Load an hourly electricity dataset from CSV.
- Answer questions about **peak hourly demand** for a specified date.
- Answer questions about **average hourly demand** for a specified date.
- Select and execute multiple Python tools to answer a single question.
- Return a clear error when no readings are available for a requested date.
- Convert structured tool results into natural-language answers.

**Example question:**

> What were the peak and average electricity demands on January 15, 2009?

With the project's historical dataset, the tools return:

| Measurement | Result |
| --- | --- |
| Peak hourly average demand | 3.364 kW at 8:00 PM |
| Daily average of hourly demand | 1.086 kW (24 observed hours) |

These values are derived from the hourly dataset used during development. The agent does not generate the underlying measurements.

## How it works

```text
User question
     |
     v
OpenAI model (selects appropriate tools)
     |
     v
Python tool dispatcher
     |-- get_peak_usage(date)
     `-- get_average_usage(date)
     |
     v
pandas queries on historical hourly data
     |
     v
Structured tool results returned to model
     |
     v
Natural-language answer
```

The model chooses which tools to request. **Local Python code executes the calculations**, and the results are supplied to the model for its answer.

## Project structure

```text
gridpulse-agent/
├── agent.py                 # OpenAI tool definitions and orchestration
├── main.py                  # Local tool tests without API requests
├── tools/
│   ├── __init__.py
│   └── energy_tools.py      # Peak and average demand functions
├── data/
│   └── gridpulse_hourly.csv # Local dataset; not tracked by Git
├── .env                     # Local API key; not tracked by Git
├── .env.example             # Template for environment variables
├── .gitignore
└── README.md
```

## Getting started

### Prerequisites

- Python 3.12 (used during development)
- An OpenAI API key with API billing enabled
- An hourly electricity CSV in the format described below

### 1. Create and activate a virtual environment

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install openai python-dotenv pandas
```

### 3. Configure the API key

Create a `.env` file in the project root:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

Never commit `.env` or a real API key.

### 4. Add the dataset

Place a CSV at `data/gridpulse_hourly.csv` with these columns:

```csv
timestamp,target_kw
2009-01-15 08:00:00,1.2
2009-01-15 09:00:00,2.4
```

- `timestamp`: the start of each hourly observation, parsed as a datetime.
- `target_kw`: average power demand during that hour, in **kilowatts (kW)**.

The development dataset originated from the **UCI Individual Household Electric Power Consumption** dataset. The original GridPulse project aggregates minute-level measurements into hourly observations, exporting its `mean_power_kw` column as `target_kw`. The CSV is intentionally excluded from Git, so you need to prepare it locally before running the agent.

### 5. Run local tests

```bash
python main.py
```

This loads the CSV and tests the Python analysis functions without making an API request.

### 6. Run the agent

```bash
python agent.py
```

Modify the question in `agent.py` to experiment with different dates or combinations of tools. API calls may incur usage charges.

## Notes on the data

- **kW measures power**, not accumulated energy. The peak returned by `get_peak_usage` is the highest **hourly average** demand for a day, not the largest instantaneous reading.
- The daily average is calculated from available non-null hourly readings. `hours_observed` indicates how many hourly values contributed.
- Missing dates or days without valid readings produce a structured no-data result instead of a fabricated measurement.
- This dataset represents one household; it is not currently a multi-household energy monitoring system.

## Roadmap

- [x] Historical data ingestion
- [x] Peak hourly demand tool
- [x] Average hourly demand tool
- [x] Multiple tool selection and execution
- [ ] Input validation, error handling, and automated tests
- [ ] Agent evaluation cases and traceable tool outcomes
- [ ] Historical comparisons and time-window summaries
- [ ] Integration with GridPulse forecasting models (e.g., XGBoost and LSTM)
- [ ] Forecast-vs-actual analysis and peak-demand evaluation
- [ ] Anomaly detection and evidence-backed alerts
- [ ] Monitoring, observability, and production-style deployment

## Data attribution

The underlying electricity measurements come from the [UCI Individual Household Electric Power Consumption dataset](https://archive.ics.uci.edu/dataset/235/individual+household+electric+power+consumption). Review the source dataset's terms and citation guidance before redistributing raw or processed data.

## Status

**Prototype / active development.** Built as a hands-on introduction to agent tool calling and as the foundation for a broader GridPulse energy intelligence system.
