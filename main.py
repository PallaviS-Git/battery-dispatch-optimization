# main.py
from agent.agent import BatteryAgent
import os
import json
from pandas import Timestamp

def convert_timestamps(obj):
    """
    Recursively convert Timestamps in dict/list to ISO strings for JSON.
    """
    if isinstance(obj, dict):
        return {k: convert_timestamps(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [convert_timestamps(x) for x in obj]
    elif isinstance(obj, Timestamp):
        return obj.isoformat()
    else:
        return obj

def main():
    file_path = os.path.join("data", "battery_data.csv")
    agent = BatteryAgent(file_path)
    results = agent.analyze_performance()

    os.makedirs("output", exist_ok=True)
    output_file = os.path.join("output", "example_output.json")

    # Convert any remaining Timestamps
    results_json_ready = convert_timestamps(results)

    with open(output_file, "w") as f:
        json.dump(results_json_ready, f, indent=4)

    print(f"Analysis complete! Output saved to {output_file}")

if __name__ == "__main__":
    main()