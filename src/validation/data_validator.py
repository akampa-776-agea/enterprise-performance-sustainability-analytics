import pandas as pd


class DataValidator:
    """
    Validates household enterprise assessment datasets
    and reports data quality errors and warnings.
    """

    REQUIRED_COLUMNS = [
        "household_id",
        "business_id",
        "business_type",
        "start_year",
        "assessment_period",
        "operating_months",
        "fixed_asset_value",
        "inventory_purchases",
        "operating_expenses",
        "sales"
    ]

    FINANCIAL_COLUMNS = [
        "fixed_asset_value",
        "inventory_purchases",
        "operating_expenses",
        "sales"
    ]

    VALID_PERIODS = {"Baseline", "Graduation"}

    def validate(self, data: pd.DataFrame) -> dict:
        errors = []
        warnings = []

        if data.empty:
            return {
                "valid": False,
                "errors": ["Dataset is empty."],
                "warnings": []
            }

        # Check required columns.
        missing_columns = [
            column for column in self.REQUIRED_COLUMNS
            if column not in data.columns
        ]

        if missing_columns:
            return {
                "valid": False,
                "errors": [
                    f"Missing required columns: {missing_columns}"
                ],
                "warnings": []
            }

        # Check required identifiers and business information.
        for column in [
            "household_id",
            "business_id",
            "business_type",
            "assessment_period"
        ]:
            missing = data[column].isna() | (
                data[column].astype("string").str.strip().eq("")
            )

            for index in data.index[missing]:
                errors.append(
                    f"Row {index}: Missing {column}."
                )

        # Check assessment periods.
        invalid_periods = ~data["assessment_period"].isin(
            self.VALID_PERIODS
        )

        for index in data.index[invalid_periods]:
            errors.append(
                f"Row {index}: Invalid assessment period."
            )

        # Check business start year.
        start_year = pd.to_numeric(
            data["start_year"], errors="coerce"
        )

        invalid_start_year = (
            start_year.isna() | (start_year < 1900)
        )

        for index in data.index[invalid_start_year]:
            errors.append(
                f"Row {index}: Invalid business start year."
            )

        # Check operating months.
        operating_months = pd.to_numeric(
            data["operating_months"], errors="coerce"
        )

        invalid_months = (
            operating_months.isna()
            | (operating_months < 0)
            | (operating_months > 12)
            | (operating_months % 1 != 0)
        )

        for index in data.index[invalid_months]:
            errors.append(
                f"Row {index}: Operating months must be an "
                "integer between 0 and 12."
            )

        # Check financial values.
        for column in self.FINANCIAL_COLUMNS:

            values = pd.to_numeric(
                data[column], errors="coerce"
            )

            missing_values = values.isna()

            for index in data.index[missing_values]:
                warnings.append(
                    f"Row {index}: Missing financial value "
                    f"for {column}."
                )

            negative_values = values < 0

            for index in data.index[negative_values]:
                errors.append(
                    f"Row {index}: Negative financial value "
                    f"for {column}."
                )

        # Zero sales are warnings, not automatic errors.
        sales = pd.to_numeric(data["sales"], errors="coerce")

        for index in data.index[sales == 0]:
            warnings.append(
                f"Row {index}: Sales are zero."
            )

        # Check duplicate business-period records.
        duplicate_records = data.duplicated(
            subset=["business_id", "assessment_period"],
            keep=False
        )

        for index in data.index[duplicate_records]:
            errors.append(
                f"Row {index}: Duplicate business-period record."
            )

        return {
            "valid": len(errors) == 0,
            "errors": errors,
            "warnings": warnings
        }