# pandas-github-check

A minimal Python project for validating your GitHub and Python setup.

This project reads a CSV file with sales data and reports basic statistics: row count, total sales, and average sales per transaction.

## Quick Start

### Prerequisites

- Python 3.9 or later
- [uv](https://docs.astral.sh/uv/) (fast Python package manager)

### Setup

```bash
# Install dependencies
uv sync

# Run the analyzer
uv run pandas-github-check

# Or run with Python directly
python -m pandas_github_check
```

### Run Tests

```bash
uv run pytest
```

### Check Code Style

```bash
uv run ruff check --fix
```

## Project Structure

```
src/pandas_github_check/
  ├── __init__.py       # Package initialization
  ├── __main__.py       # Entry point
  └── analyzer.py       # Core analysis logic

data/
  └── sales.csv         # Sample dataset

tests/
  └── test_analyzer.py  # Unit tests
```

## What It Does

The analyzer reads `data/sales.csv` and prints:
- Number of rows (transactions)
- Total sales (sum of all sales)
- Average sales per transaction

## Example Output

```
Analyzed 10 transactions
Total sales: $2,470.00
Average sales: $247.00
```

## Development

See [CLAUDE.md](CLAUDE.md) for engineering practices, code style, and git hygiene guidelines.
