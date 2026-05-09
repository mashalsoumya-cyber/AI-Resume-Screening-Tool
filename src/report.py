import pandas as pd
import os

def save_report(results):
    os.makedirs("outputs", exist_ok=True)
    df = pd.DataFrame(results)
    df = df.sort_values(by="Score", ascending=False)
    output_path = "outputs/resume_screening_report.csv"
    df.to_csv(output_path, index=False)
    return df, output_path