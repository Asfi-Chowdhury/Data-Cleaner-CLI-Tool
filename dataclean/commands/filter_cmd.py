"""`dataclean filter` — keep rows matching a pandas query expression."""
import click

from dataclean.io_utils import load_data, save_data


@click.command()
@click.argument("file", type=click.Path(exists=True))
@click.option("-o", "--output", required=True, help="Path to write the filtered file to.")
@click.option(
    "--query",
    required=True,
    help='Pandas query expression, e.g. "age > 30 and country == \'CA\'"',
)
@click.option("--sheet", default=None, help="Sheet name (Excel files only).")
def filter_cmd(file, output, query, sheet):
    """Filter FILE by a query expression and write matching rows to --output.

    Example:

        dataclean filter sales.csv -o big_sales.csv --query "revenue > 1000"
    """
    table = load_data(file, sheet=sheet)
    start_rows = len(table)
    try:
        kept = table.query(query)
    except Exception as exc:
        raise click.BadParameter(f"Invalid query expression: {exc}")

    save_data(kept, output)
    click.secho("Done.", fg="green", bold=True)
    click.echo(f"  Matched {len(kept):,} of {start_rows:,} rows")
    click.echo(f"  Saved to: {output}")
