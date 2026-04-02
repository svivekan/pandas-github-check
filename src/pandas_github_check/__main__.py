"""Main entry point for the sales analyzer."""

from pathlib import Path

from pandas_github_check.analyzer import analyze_sales, load_sales_data


def main() -> None:
    """Run the sales analyzer."""
    data_dir = Path(__file__).parent.parent.parent / "data"
    csv_path = data_dir / "sales.csv"

    df = load_sales_data(str(csv_path))
    stats = analyze_sales(df)

    print(f"Analyzed {stats['row_count']} transactions")
    print(f"Total sales: ${stats['total_sales']:,.2f}")
    print(f"Average sales: ${stats['average_sales']:,.2f}")


if __name__ == "__main__":
    main()
