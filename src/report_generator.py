import os
import pandas as pd


def export_records(records, output_path="exports/invoice_report.csv"):
    os.makedirs("exports", exist_ok=True)
    df = pd.DataFrame(records)
    df.to_csv(output_path, index=False, encoding="utf-8-sig")
    return output_path