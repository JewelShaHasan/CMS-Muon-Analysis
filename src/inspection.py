def inspect_structure(df):
    results = {}

    results["rows"] = len(df)
    results["columns"] = len(df.columns)

    results["column_names"] = list(df.columns)
    results["data_types"] = {
        columns: str(dtype)
        for columns, dtype in df.dtypes.items()
    }

    results["missing_values"] = (
        df.isnull().sum().to_dict()

    )

    results["duplicate_rows"] = int(
        df.duplicated().sum()

    )

    results["numeric_coloumns"] = list(
        df.select_dtypes(include="number").columns

    )

    results["non_numeric_coloumns"] = list(
        df.select_dtypes(exclude="number").columns
    )


    return results