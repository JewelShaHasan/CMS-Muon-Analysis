from pathlib import Path
import pandas as pd


def load_dataset(filename):
    filename = Path(filename)

    if not filename.exists():
        raise FileNotFoundError(
            f"datasets not found: {filename}"
        )
    if filename.suffix.lower() != ".csv":
        raise ValueError("Expected a CSV dataset.")
    df = pd.read_csv(filename)

    if df.empty:
        raise ValueError("Dataset is empty")

    return df