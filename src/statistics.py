def calculate_statistics(df):
    numeric = df.select_dtypes(include="number")
    if numeric.empty:
        return None

    return numeric.describe().T