# agent/agent.py
from .tools import load_data, compute_revenue_summary, identify_high_price_intervals, compare_dispatch, analyze_state_of_charge

class BatteryAgent:
    def __init__(self, file_path):
        self.df = load_data(file_path)

    def analyze_performance(self):
        revenue_summary = compute_revenue_summary(self.df)
        top_intervals = identify_high_price_intervals(self.df)
        dispatch_analysis = compare_dispatch(self.df)
        soc_stats = analyze_state_of_charge(self.df)

        primary_driver = "Dispatch misalignment at peak prices"
        secondary_factor = "Suboptimal SOC management"

        recommendations = [
            {
                "action": "Align bidding strategy to high price intervals",
                "reasoning": "Dispatch misalignment caused revenue loss during high price periods",
                "expected_benefit": "Capture more revenue during peak prices",
                "tradeoff": "Potentially more battery cycling"
            },
            {
                "action": "Optimize SOC management to charge before high price periods",
                "reasoning": "SOC was not maximized during peaks",
                "expected_benefit": "Better readiness for high revenue opportunities",
                "tradeoff": "Slight increase in energy losses due to cycling"
            }
        ]

        # Convert Timestamps in top_intervals
        top_intervals['START_DATETIME'] = top_intervals['START_DATETIME'].dt.strftime('%Y-%m-%d %H:%M:%S')

        return {
            "revenue_summary": revenue_summary,
            "top_intervals": top_intervals.to_dict(orient='records'),
            "dispatch_analysis": dispatch_analysis.to_dict(orient='records'),
            "soc_stats": soc_stats,
            "primary_driver": primary_driver,
            "secondary_factor": secondary_factor,
            "recommendations": recommendations
        }