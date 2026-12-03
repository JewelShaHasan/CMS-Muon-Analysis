from pathlib import Path


def generate_report(structure, statistics, figures, output_path):
    output_path = Path(output_path)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    lines = ["# CMS Dataset Comprehension Report", "", "## Dataset structure", f"- Rows: {structure['rows']}",
             f"- Columns: {structure['columns']}", "", "## Variables"]


    for column, dtype in structure["data_types"].items():
        lines.append(f"- {column}: {dtype}")



    lines += ["", "## Missing Values"]

    for column, count in structure["missing_values"].items():
        lines.append(f"- {column}: {count}")


    lines += ["", f"## Duplicate rows: {structure['duplicate_rows']}", "", "## Descriptive statistics"]

    if statistics is not None:
        lines.append(statistics.to_markdown())

    lines += ["", "## Generated Figures"]


    for figure in figures:
        lines.append(f"- `{figure}`")

    lines += ["", "## Interpretation", "", "Physical interpretation has not yet performed.", "Variable meanings and datasets structure must be verified", "Against the original CERN documentation."]

    output_path.write_text("\n".join(lines), encoding="utf-8")

    print(f"Report: {output_path.resolve()} ")
    


