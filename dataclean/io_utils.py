"""Read/write helpers for csv, tsv, excel, and json files."""
from pathlib import Path

import pandas as pd

SUPPORTED_EXTENSIONS = {".csv", ".tsv", ".xlsx", ".xls", ".json"}


def load_data(path: str, sheet: str | None = None) -> pd.DataFrame:
    """Load a file into a DataFrame based on its extension."""
    fp = Path(path)
    if not fp.exists():
        raise FileNotFoundError(f"No such file: {path}")

    suffix = fp.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(fp)
    elif suffix == ".tsv":
        return pd.read_csv(fp, sep="\t")
    elif suffix in (".xlsx", ".xls"):
        return pd.read_excel(fp, sheet_name=sheet or 0)
    elif suffix == ".json":
        return pd.read_json(fp)
    else:
        raise ValueError(
            f"Unsupported file type '{suffix}'. Supported: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
        )


def save_data(table: pd.DataFrame, path: str, sheet: str = "Sheet1") -> None:
    """Write a DataFrame to a file based on its extension."""
    fp = Path(path)
    suffix = fp.suffix.lower()
    fp.parent.mkdir(parents=True, exist_ok=True)

    if suffix == ".csv":
        table.to_csv(fp, index=False)
    elif suffix == ".tsv":
        table.to_csv(fp, sep="\t", index=False)
    elif suffix in (".xlsx", ".xls"):
        table.to_excel(fp, index=False, sheet_name=sheet)
    elif suffix == ".json":
        table.to_json(fp, orient="records", indent=2)
    else:
        raise ValueError(
            f"Unsupported output type '{suffix}'. Supported: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
        )
