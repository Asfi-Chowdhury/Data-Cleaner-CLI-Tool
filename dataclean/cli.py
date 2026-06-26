"""dataclean — a CLI for cleaning, inspecting, filtering, and converting tabular data."""
import click

from dataclean.commands.clean import clean
from dataclean.commands.convert import convert
from dataclean.commands.filter_cmd import filter_cmd
from dataclean.commands.inspect import inspect
from dataclean.commands.merge import merge


@click.group()
@click.version_option(package_name="dataclean")
def cli():
    """dataclean: quick, scriptable cleanup and inspection for CSV/Excel/JSON files."""
    pass


cli.add_command(inspect)
cli.add_command(clean)
cli.add_command(convert)
cli.add_command(filter_cmd, name="filter")
cli.add_command(merge)


if __name__ == "__main__":
    cli()
