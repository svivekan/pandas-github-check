"""Tests for the sales analyzer."""

import pandas as pd
import pytest

from pandas_github_check.analyzer import analyze_sales, load_sales_data


@pytest.fixture
def sample_data():
    """Create sample sales data for testing."""
    return pd.DataFrame({
        "product": ["Widget A", "Widget B"],
        "sales": [100.0, 200.0],
    })


def test_analyze_sales(sample_data):
    """Test that analyze_sales calculates correct statistics."""
    stats = analyze_sales(sample_data)

    assert stats["row_count"] == 2
    assert stats["total_sales"] == 300.0
    assert stats["average_sales"] == 150.0


def test_load_sales_data(tmp_path):
    """Test that load_sales_data reads CSV files correctly."""
    csv_file = tmp_path / "test_sales.csv"
    csv_file.write_text("product,sales\nWidget,100.0\n")

    df = load_sales_data(str(csv_file))

    assert len(df) == 1
    assert df.loc[0, "product"] == "Widget"
    assert df.loc[0, "sales"] == 100.0
