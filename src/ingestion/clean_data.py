def clean_data(df):
    """
    Clean the dataset:
    - Handle missing values
    - Convert all data to string
    - Remove extra spaces
    """

    # 1. Fill missing values
    df = df.fillna("")

    # 2. Convert all columns to string
    for col in df.columns:
        df[col] = df[col].astype(str)

    # 3. Strip spaces column-wise (safer than applymap)
    for col in df.columns:
        df[col] = df[col].str.strip()

    print("✅ Data cleaned successfully")

    return df