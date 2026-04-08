# agent/tools.py
import pandas as pd

def load_data(file_path):
    """
    Load CSV and clean column names.
    """
    df = pd.read_csv(file_path)
    df.columns = df.columns.str.strip()  # remove any spaces
    df['START_DATETIME'] = pd.to_datetime(df['START_DATETIME'])
    return df

def compute_revenue_summary(df):
    """
    Compute total historical vs perfect revenue.
    Uses SCENARIO_NAME and SCHEDULE_TYPE to distinguish scenarios.
    """
    total_historical = df[(df['SCENARIO_NAME'] == 'historical') & (df['SCHEDULE_TYPE'] == 'cleared')]['REVENUE'].sum()
    total_perfect = df[(df['SCENARIO_NAME'] == 'perfect') & (df['SCHEDULE_TYPE'] == 'cleared')]['REVENUE'].sum()
    gap = total_perfect - total_historical
    return {"historical": total_historical, "perfect": total_perfect, "gap": gap}

def identify_high_price_intervals(df, top_n=5):
    """
    Return top N intervals with highest market price.
    """
    return df.nlargest(top_n, 'PRICE_ENERGY')[['START_DATETIME', 'PRICE_ENERGY']]

def compare_dispatch(df):
    """
    Compute the gap between expected and cleared dispatch.
    """
    pivot_df = df.pivot_table(
        index=['SCENARIO_NAME', 'START_DATETIME'],
        columns='SCHEDULE_TYPE',
        values='DISCHARGE_ENERGY'
    ).reset_index()

    if 'expected' not in pivot_df.columns or 'cleared' not in pivot_df.columns:
        raise KeyError("Expected or cleared dispatch columns not found after pivot.")

    pivot_df['dispatch_gap'] = pivot_df['expected'] - pivot_df['cleared']

    # Convert Timestamp to string for JSON
    pivot_df['START_DATETIME'] = pivot_df['START_DATETIME'].dt.strftime('%Y-%m-%d %H:%M:%S')
    
    return pivot_df[['SCENARIO_NAME', 'START_DATETIME', 'expected', 'cleared', 'dispatch_gap']]

def analyze_state_of_charge(df):
    """
    Return SOC statistics: min, max, average.
    """
    return {
        "min_soc": df['SOC'].min(),
        "max_soc": df['SOC'].max(),
        "avg_soc": df['SOC'].mean()
    }   