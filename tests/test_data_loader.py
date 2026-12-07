import pandas as pd
import pytest

from src.data_management.data_loader import DataLoader


def test_load_csv_file(tmp_path):
    file_path = tmp_path / "businesses.csv"

    pd.DataFrame({
        "Business Type": ["Retail", "Tailoring"],
        "Sales": [500000, 300000]
    }).to_csv(file_path, index=False)

    loader = DataLoader()
    data = loader.load_data(str(file_path))

    assert len(data) == 2
    assert "Business Type" in data.columns


def test_load_excel_file(tmp_path):
    file_path = tmp_path / "businesses.xlsx"

    pd.DataFrame({
        "Business Type": ["Retail", "Tailoring"],
        "Sales": [500000, 300000]
    }).to_excel(file_path, index=False)

    loader = DataLoader()
    data = loader.load_data(str(file_path))

    assert len(data) == 2


def test_file_not_found():
    loader = DataLoader()

    with pytest.raises(FileNotFoundError):
        loader.load_data("missing_file.csv")


def test_unsupported_file_format(tmp_path):
    file_path = tmp_path / "businesses.txt"
    file_path.write_text("Test data")

    loader = DataLoader()

    with pytest.raises(ValueError):
        loader.load_data(str(file_path))


def test_empty_dataset_rejected(tmp_path):
    file_path = tmp_path / "empty.csv"
    pd.DataFrame().to_csv(file_path, index=False)

    loader = DataLoader()

    with pytest.raises(ValueError):
        loader.load_data(str(file_path))


def test_standardize_column_names():
    data = pd.DataFrame({
        "Business Type": ["Retail"],
        "Monthly Sales": [500000]
    })

    standardized = DataLoader.standardize_columns(data)

    assert list(standardized.columns) == [
        "business_type",
        "monthly_sales"
    ]
# python -m pytest tests/test_data_loader.py -v