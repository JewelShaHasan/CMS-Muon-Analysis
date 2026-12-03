
from pathlib import Path
import matplotlib.pyplot as plt


def generate_histograms(df, output_dir):

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    numeric = df.select_dtypes(include="number")

    generated = []

    for column in numeric.columns:

        values = df[column].dropna()

        if values.empty:
            continue

        plt.figure(figsize=(8, 5))

        plt.hist(values, bins=50)

        plt.title(f"Distribution of {column}")
        plt.xlabel(column)
        plt.ylabel("Frequency")

        plt.tight_layout()

        filepath = output_dir / f"{column}.png"

        plt.savefig(filepath, dpi=200)
        plt.close()

        generated.append(str(filepath))

    return generated
