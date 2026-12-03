from src.loader import load_dataset
from src.inspection import inspect_structure
from src.statistics import calculate_statistics
from src.visualization import generate_histograms
from src.reporting import generate_report

def main():
    print("=" * 50)
    print("=" * 25)
    print("CMS Data Inspector v0 - Under Development")
    print("=" * 25)
    print("=" * 50)

    dataset_path = "data/dimuon-Jpsi.csv"
    print("\n[1/4] Loading Datasets..")

    df = load_dataset(dataset_path)
    print("\n[2/4] Inspecting structure..")
    structure = inspect_structure(df)

    print("\n[3/4] Calculating statistics.. ")
    stats = calculate_statistics(df)
    print("\n[4/4] Generating visualizations..")
    figures = generate_histograms(df, "figures")
    generate_report(structure, stats, figures, "reports/data_comprehension.md")

    print("\nAnalysis done lil bro.")
    print(f"Rows: {structure['rows']}")
    print(f"Columns: {structure['columns']}")

    print("Report: reports/data_comprehension.md")
    print("Figures: figures/")

if __name__ == "__main__":
    main()
