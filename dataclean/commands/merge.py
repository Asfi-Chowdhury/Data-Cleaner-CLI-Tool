"""`dataclean merge` — concatenate multiple files of the same shape."""
import click

from dataclean.io_utils import load_data, save_data


@click.command()
@click.argument("files", nargs=-1, required=True, type=click.Path(exists=True))
@click.option("-o", "--output", required=True, help="Path to write the merged file to.")
@click.option(
    "--how",
    type=click.Choice(["concat", "outer-join"]),
    default="concat",
    help="'concat' stacks rows (default); 'outer-join' aligns by columns even if they differ.",
)
def merge(files, output, how):
    """Merge two or more FILES (CSV/Excel/JSON) into a single OUTPUT file.

    Example:

        dataclean merge jan.csv feb.csv mar.csv -o q1.csv
    """
    import pandas as pd

    tables = [load_data(path) for path in files]

    # warn if columns don't line up across files
    if how == "concat":
        shared = set(tables[0].columns)
        for t in tables[1:]:
            shared &= set(t.columns)
        if len(shared) < len(tables[0].columns):
            click.secho(
                "Warning: input files have differing columns; consider --how outer-join",
                fg="yellow",
            )

    combined = pd.concat(tables, ignore_index=True, sort=False)
    save_data(combined, output)
    click.secho(f"Merged {len(files)} files -> {output} ({len(combined):,} total rows)", fg="green")
