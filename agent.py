import json
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

from tools.energy_tools import get_peak_usage, get_average_usage

# 1. Configure OpenAI
load_dotenv()
client = OpenAI()

# 2. Load real GridPulse data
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

# 3. Define available tools
tools = [
    {
        "type": "function",
        "name": "get_peak_usage",
        "description": "Find the highest hourly electricity demand on a date.",
        "parameters": {
            "type": "object",
            "properties": {
                "date": {
                    "type": "string",
                    "description": "Date in YYYY-MM-DD format"
                }
            },
            "required": ["date"],
            "additionalProperties": False
        },
        "strict": True
    },
    {
        "type": "function",
        "name": "get_average_usage",
        "description": "Calculate average hourly electricity demand for a date.",
        "parameters": {
            "type": "object",
            "properties": {
                "date": {
                    "type": "string",
                    "description": "Date in YYYY-MM-DD format"
                }
            },
            "required": ["date"],
            "additionalProperties": False
        },
        "strict": True
    }
]

# 4. Ask the model a question
response = client.responses.create(
    model="gpt-4.1-mini",
    instructions=(
        "You are a GridPulse energy analyst. "
        "Use tools for questions requiring electricity data. "
        "Never invent consumption readings."
    ),
    tools=tools,
    input="What were the peak and average electricity demands on January 15, 2009?"
)

# 5. Execute requested tools
tool_outputs = []

for item in response.output:
    if item.type != "function_call":
        continue

    arguments = json.loads(item.arguments)

    if item.name == "get_peak_usage":
        result = get_peak_usage(
            data=energy_data,
            date=arguments["date"]
        )

    elif item.name == "get_average_usage":
        result = get_average_usage(
            data=energy_data,
            date=arguments["date"]
        )

    else:
        raise ValueError(f"Unknown tool: {item.name}")

    print("Tool selected:", item.name)
    print("Arguments:", arguments)
    print("Tool result:", result)

    tool_outputs.append({
        "type": "function_call_output",
        "call_id": item.call_id,
        "output": json.dumps(result)
    })

# 6. Return tool results to the model
if tool_outputs:
    final_response = client.responses.create(
        model="gpt-4.1-mini",
        previous_response_id=response.id,
        tools=tools,
        input=tool_outputs
    )

    print("\nAgent answer:")
    print(final_response.output_text)

else:
    print("\nAgent answer:")
    print(response.output_text)