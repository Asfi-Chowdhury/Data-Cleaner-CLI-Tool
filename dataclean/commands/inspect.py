"""`dataclean inspect` — print a quick diagnostic summary of a dataset."""
import click
from tabulate import tabulate

from dataclean.io_utils import load_data


@click.command()
@click.argument("file", type=click.Path(exists=True))
@click.option("--sheet", default=None, help="Sheet name (Excel files only).")
@click.option("--full", is_flag=True, help="Show full column-by-column dtype/missing breakdown.")
def inspect(file, sheet, full):
    """Show shape, dtypes, missing values, and duplicate counts for FILE."""
    table = load_data(file, sheet=sheet)

    click.secho(f"\nFile: {file}", fg="cyan", bold=True)
    click.echo(f"Rows: {len(table):,}   Columns: {len(table.columns)}")

    # duplicate rows
    dupes = table.duplicated().sum()
    click.secho(f"Duplicate rows: {dupes:,}", fg="yellow" if dupes else "green")

    # missing values
    gaps = table.isna().sum().sum()
    click.secho(f"Total missing values: {gaps:,}", fg="yellow" if gaps else "green")

    if not full:
        click.echo("\nRun with --full for a per-column breakdown.")
        click.echo()
        return

    summary = []
    for name in table.columns:
        col_gaps = table[name].isna().sum()
        pct = (col_gaps / len(table) * 100) if len(table) else 0
        summary.append([name, str(table[name].dtype), col_gaps, f"{pct:.1f}%", table[name].nunique()])

    click.echo()
    click.echo(tabulate(summary, headers=["Column", "Dtype", "Missing", "Missing %", "Unique"], tablefmt="simple"))
    click.echo()
