import pandas as pd

from src.validation.data_validator import DataValidator


def create_valid_dataset():
    return pd.DataFrame({
        "household_id": ["HH001", "HH002"],
        "business_id": ["BUS001", "BUS002"],
        "business_type": ["retail", "tailoring"],
        "start_year": [2020, 2022],
        "assessment_period": ["Baseline", "Graduation"],
        "operating_months": [12, 9],
        "fixed_asset_value": [500000, 300000],
        "inventory_purchases": [200000, 100000],
        "operating_expenses": [50000, 40000],
        "sales": [400000, 250000]
    })


def test_valid_dataset():
    result = DataValidator().validate(create_valid_dataset())

    assert result["valid"] is True
    assert result["errors"] == []


def test_missing_required_column():
    data = create_valid_dataset().drop(columns=["business_id"])

    result = DataValidator().validate(data)

    assert result["valid"] is False
    assert any("Missing required columns" in error
               for error in result["errors"])


def test_invalid_assessment_period():
    data = create_valid_dataset()
    data.loc[0, "assessment_period"] = "Midline"

    result = DataValidator().validate(data)

    assert result["valid"] is False


def test_invalid_operating_months():
    data = create_valid_dataset()
    data.loc[0, "operating_months"] = 15

    result = DataValidator().validate(data)

    assert result["valid"] is False


def test_negative_financial_value():
    data = create_valid_dataset()
    data.loc[0, "sales"] = -50000

    result = DataValidator().validate(data)

    assert result["valid"] is False


def test_missing_financial_value_is_warning():
    data = create_valid_dataset()
    data.loc[0, "sales"] = None

    result = DataValidator().validate(data)

    assert result["valid"] is True
    assert len(result["warnings"]) > 0


def test_zero_sales_is_warning():
    data = create_valid_dataset()
    data.loc[0, "sales"] = 0

    result = DataValidator().validate(data)

    assert result["valid"] is True
    assert any("Sales are zero" in warning
               for warning in result["warnings"])


def test_duplicate_business_period():
    data = create_valid_dataset()
    duplicate = data.iloc[[0]].copy()

    data = pd.concat([data, duplicate], ignore_index=True)

    result = DataValidator().validate(data)

    assert result["valid"] is False
    assert any("Duplicate business-period" in error
               for error in result["errors"])


def test_empty_dataset():
    data = pd.DataFrame()

    result = DataValidator().validate(data)

    assert result["valid"] is False
    assert "Dataset is empty." in result["errors"]
# python -m pytest tests/test_data_validator.py -v