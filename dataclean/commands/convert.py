"""`dataclean convert` — convert between CSV, TSV, Excel, and JSON."""
import click

from dataclean.io_utils import load_data, save_data


@click.command()
@click.argument("file", type=click.Path(exists=True))
@click.argument("output", type=click.Path())
@click.option("--sheet", default=None, help="Sheet name to read (Excel input only).")
def convert(file, output, sheet):
    """Convert FILE to OUTPUT, inferring formats from file extensions.

    Example:

        dataclean convert report.xlsx report.csv
    """
    table = load_data(file, sheet=sheet)
    save_data(table, output)
    click.secho(f"Converted {file} -> {output} ({len(table):,} rows)", fg="green")
