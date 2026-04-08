# Battery Dispatch Optimization Agent ⚡

This project analyzes battery storage performance in electricity markets.  
It compares how a battery **actually operated** versus how it **could have performed with perfect foresight**, providing actionable recommendations for trading and dispatch improvements.

## **Project Structure**
battery-dispatch-optimization/
│
├── agent/
│ ├── init.py
│ ├── agent.py # BatteryAgent class
│ └── tools.py # Analysis tools (load_data, revenue, dispatch, SOC)
│
├── data/
│ └── battery_data.csv # Input CSV file
│
├── output/
│ └── example_output.json # Generated results
│
├── main.py # Run the agent
└── README.md

## **Requirements**

- Python 3.9+
- pandas

Install dependencies:

```bash
pip install pandas

How to Run:
1.Place your battery CSV file in the data/ folder.

2.Run the agent:
python main.py

3.Output will be saved as:
output/example_output.json
This JSON contains:
Revenue summary (historical vs perfect)
Top price intervals
Dispatch analysis (expected vs cleared)
State of Charge (SOC) statistics
Primary and secondary drivers of performance gaps
Two actionable recommendations
***************************************************
High-Level Approach:
Load Data-
Read CSV and clean column names; convert timestamps.
Compute Revenue Summary-
Compare historical cleared revenue vs perfect cleared revenue to quantify the performance gap.
Identify Key Intervals-
Find top N intervals with highest market prices to highlight revenue opportunities.
Analyze Dispatch-
Pivot expected vs cleared dispatch and calculate the gap to identify misalignment.
Analyze SOC-
Compute min, max, and average State of Charge to assess battery readiness.
Generate Recommendations-
Based on revenue and dispatch gaps, produce practical, evidence-backed actions.
****************************************************
The BatteryAgent class uses tools from tools.py instead of processing raw data directly.

Example Input / Output:
Sample CSV row:
SCENARIO_NAME,SCHEDULE_TYPE,START_DATETIME,SOC,CHARGE_ENERGY,DISCHARGE_ENERGY,PRICE_ENERGY,REVENUE
historical,cleared,2026-01-26 04:00:00+10:00,42.63,0,0.08046,50.93864,3.80733

Corresponding output JSON snippet:
{
    "revenue_summary": {
        "historical": 123.45,
        "perfect": 150.67,
        "gap": 27.22
    },
    "top_intervals": [
        {"START_DATETIME": "2026-01-26 14:30:00", "PRICE_ENERGY": 65.12},
        {"START_DATETIME": "2026-01-26 15:00:00", "PRICE_ENERGY": 63.45}
    ],
    "dispatch_analysis": [
        {
            "SCENARIO_NAME": "historical",
            "START_DATETIME": "2026-01-26 04:00:00",
            "expected": 0.0,
            "cleared": 0.0,
            "dispatch_gap": 0.0
        }
    ],
    "soc_stats": {"min_soc": 42.0, "max_soc": 95.0, "avg_soc": 60.5},
    "primary_driver": "Dispatch misalignment at peak prices",
    "secondary_factor": "Suboptimal SOC management",
    "recommendations": [
        {
            "action": "Align bidding strategy to high price intervals",
            "reasoning": "Dispatch misalignment caused revenue loss during high price periods",
            "expected_benefit": "Capture more revenue during peak prices",
            "tradeoff": "Potentially more battery cycling"
        }
    ]
}
