from src.ingestion.load_data import load_csv
from src.ingestion.clean_data import clean_data
from src.pipeline.pipeline import process_row
import pandas as pd


def run_pipeline():

    # 1. Load data
    df = load_csv("data/raw/data.csv")

    # 2. Clean data
    df = clean_data(df)

    final_data = []

    # 3. Process each row
    for i, row in df.iterrows():

        print(f"Processing row {i+1}/{len(df)}")

        result = process_row(row)

        final_data.append(result)

    # 4. Convert to DataFrame
    final_df = pd.DataFrame(final_data)

    # 5. Save output
    final_df.to_json("data/processed/final_output.json", orient="records", indent=4)

    print("✅ Pipeline completed successfully!")
    print("📁 Output saved in data/processed/final_output.json")


if __name__ == "__main__":
    run_pipeline()