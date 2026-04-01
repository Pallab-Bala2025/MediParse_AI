import pandas as pd


def load_csv(file_path):
    """
    Load CSV file into pandas DataFrame
    """

    try:
        df = pd.read_csv(file_path)

        print("✅ Data loaded successfully")
        print(f"📊 Rows: {df.shape[0]}, Columns: {df.shape[1]}")

        return df

    except Exception as e:
        print("❌ Error loading file:", e)
        return None

