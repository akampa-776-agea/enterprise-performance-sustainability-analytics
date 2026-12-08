from io import BytesIO

import pandas as pd

from src.data_management.synthetic_data_generator import SyntheticDataGenerator
from src.data_management.excel_data_service import ExcelDataService


def test_export_creates_expected_excel_sheets():
    generated = SyntheticDataGenerator(seed=42).generate_dataset(25)
    content = ExcelDataService.to_excel_bytes(
        generated["households"], generated["challenge_reports"]
    )
    sheets = pd.read_excel(BytesIO(content), sheet_name=None)
    assert set(sheets) == {
        "Households", "Businesses", "Business_Assessments", "Business_Challenges"
    }
    assert len(sheets["Households"]) == 25
    assert len(sheets["Business_Assessments"]) > 0


def test_exported_workbook_can_be_reimported_without_losing_empty_households():
    generated = SyntheticDataGenerator(seed=42).generate_dataset(40)
    content = ExcelDataService.to_excel_bytes(
        generated["households"], generated["challenge_reports"]
    )
    sheets = pd.read_excel(BytesIO(content), sheet_name=None)
    assessments = sheets["Business_Assessments"].merge(
        sheets["Business_Challenges"][
            ["business_id", "assessment_period", "challenge_codes", "other_description"]
        ], on=["business_id", "assessment_period"], how="left"
    )
    households, reports, validation = ExcelDataService.from_dataframe(
        assessments, household_data=sheets["Households"]
    )
    assert validation["valid"]
    assert len(households) == 40
    assert sum(h.get_business_count() for h in households) == len(sheets["Businesses"])
    assert len(reports) == len(generated["challenge_reports"])


def test_import_rejects_missing_required_columns():
    import pytest
    with pytest.raises(ValueError, match="failed validation"):
        ExcelDataService.from_dataframe(pd.DataFrame({"household_id": ["HH001"]}))
