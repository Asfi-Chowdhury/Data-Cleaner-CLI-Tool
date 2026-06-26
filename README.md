# dataclean

A small command-line utility for inspecting, cleaning, filtering, converting, and
merging tabular data files (CSV, TSV, Excel, JSON). Built with [Click](https://click.palletsprojects.com/)
and [pandas](https://pandas.pydata.org/).

## Install

From this folder:

```bash
pip install -e .
```

This installs a `dataclean` command on your PATH (editable mode, so code changes
take effect immediately without reinstalling).

## Commands

### `dataclean inspect FILE [--full]`
Quick diagnostic: row/column counts, duplicate count, total missing values.
`--full` adds a per-column breakdown (dtype, missing %, unique values).

```bash
dataclean inspect sales.xlsx --full
```

### `dataclean clean FILE -o OUTPUT [options]`
Common cleaning operations in one pass:
- `--dedupe` / `--no-dedupe` — drop exact duplicate rows (default: on)
- `--strip` / `--no-strip` — trim whitespace from text columns (default: on)
- `--standardize-columns` / `--no-standardize-columns` — rename columns to `lower_snake_case` (default: on)
- `--fillna VALUE` — fill missing cells with a value
- `--dropna-cols col1,col2` — drop rows missing any of the listed columns

```bash
dataclean clean messy.xlsx -o clean.csv --fillna unknown
```

> Note: `--fillna` with a text value (e.g. `unknown`) will convert numeric columns
> that contain missing values into text columns, since pandas can't mix numbers
> and strings in one column. If you need to keep a column numeric, omit `--fillna`
> or use `--dropna-cols` for that column instead.

### `dataclean filter FILE -o OUTPUT --query "EXPR"`
Keep rows matching a [pandas query expression](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.query.html).

```bash
dataclean filter sales.csv -o big_sales.csv --query "revenue > 1000 and country == 'CA'"
```

### `dataclean convert FILE OUTPUT`
Convert between CSV, TSV, Excel, and JSON — format is inferred from each file's extension.

```bash
dataclean convert report.xlsx report.csv
```

### `dataclean merge FILE1 FILE2 [...] -o OUTPUT`
Stack multiple files with the same (or similar) columns into one.

```bash
dataclean merge jan.csv feb.csv mar.csv -o q1_combined.csv
```

## Project layout

```
dataclean/
  pyproject.toml          # packaging + entry point (dataclean = dataclean.cli:cli)
  dataclean/
    cli.py                 # top-level Click group, wires up subcommands
    io_utils.py            # shared load_data / save_data helpers
    commands/
      inspect.py
      clean.py
      filter_cmd.py
      convert.py
      merge.py
```

## Extending it

Adding a new subcommand is 3 steps:
1. Create `dataclean/commands/your_command.py` with a `@click.command()` function.
2. Import it in `dataclean/cli.py` and register it with `cli.add_command(...)`.
3. Reinstall isn't needed in editable mode — just run `dataclean your-command --help`.
