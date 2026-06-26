"""`dataclean clean` — common cleaning operations on a dataset."""
import re

import click
import pandas as pd

from dataclean.io_utils import load_data, save_data


def _to_snake_case(label: str) -> str:
    label = str(label).strip()
    label = re.sub(r"[^\w]+", "_", label)
    label = re.sub(r"_+", "_", label).strip("_")
    return label.lower()


@click.command()
@click.argument("file", type=click.Path(exists=True))
@click.option("-o", "--output", required=True, help="Path to write the cleaned file to.")
@click.option("--sheet", default=None, help="Sheet name (Excel files only).")
@click.option("--dedupe/--no-dedupe", default=True, help="Drop exact duplicate rows.")
@click.option("--strip/--no-strip", default=True, help="Strip leading/trailing whitespace from text cells.")
@click.option(
    "--standardize-columns/--no-standardize-columns",
    default=True,
    help="Rename columns to lower_snake_case.",
)
@click.option(
    "--fillna",
    default=None,
    help="Value to fill missing cells with (e.g. 0 or 'unknown'). Omit to leave NaNs as-is.",
)
@click.option(
    "--dropna-cols",
    default=None,
    help="Comma-separated column names: drop rows where any of these are missing.",
)
def clean(file, output, sheet, dedupe, strip, standardize_columns, fillna, dropna_cols):
    """Clean FILE and write the result to --output.

    Example:

        dataclean clean messy.xlsx -o clean.csv --fillna unknown
    """
    table = load_data(file, sheet=sheet)
    start_rows = len(table)

    # rename columns
    if standardize_columns:
        table.columns = [_to_snake_case(name) for name in table.columns]

    # trim text cells
    if strip:
        for name in table.select_dtypes(include="object").columns:
            table[name] = table[name].astype(str).str.strip().replace({"nan": pd.NA})

    # drop rows missing required columns
    if dropna_cols:
        required = [name.strip() for name in dropna_cols.split(",")]
        unknown = [name for name in required if name not in table.columns]
        if unknown:
            raise click.BadParameter(f"Columns not found: {', '.join(unknown)}")
        table = table.dropna(subset=required)

    # fill remaining gaps
    if fillna is not None:
        table = table.fillna(fillna)

    # drop duplicates
    dupes_removed = 0
    if dedupe:
        before = len(table)
        table = table.drop_duplicates()
        dupes_removed = before - len(table)

    save_data(table, output)

    click.secho("Done.", fg="green", bold=True)
    click.echo(f"  Rows: {start_rows:,} -> {len(table):,}")
    if dupes_removed:
        click.echo(f"  Removed {dupes_removed:,} duplicate row(s)")
    click.echo(f"  Saved to: {output}")
