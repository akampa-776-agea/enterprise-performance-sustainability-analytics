"""Excel export and tabular-data conversion for enterprise monitoring."""
from __future__ import annotations

from io import BytesIO
import pandas as pd

from src.models.household import Household
from src.models.business import Business
from src.models.business_assessment import BusinessAssessment
from src.models.business_challenge import BusinessChallengeReport
from src.validation.data_validator import DataValidator


class ExcelDataService:
    """Convert the system's object model to/from portable tabular files."""

    @staticmethod
    def to_dataframes(households, challenge_reports):
        household_rows, business_rows, assessment_rows = [], [], []
        for household in households:
            household_rows.append({"household_id": household.household_id,
                                   "business_count": household.get_business_count()})
            for business in household.businesses:
                business_rows.append({"household_id": household.household_id,
                                      "business_id": business.business_id,
                                      "business_type": business.business_type,
                                      "start_year": business.start_year,
                                      "capital_source": business.capital_source})
                for assessment in business.assessments:
                    assessment_rows.append({
                        "household_id": household.household_id,
                        "business_id": business.business_id,
                        "business_type": business.business_type,
                        "start_year": business.start_year,
                        "capital_source": business.capital_source,
                        "assessment_period": assessment.assessment_period,
                        "assessment_year": assessment.assessment_year,
                        "operating_months": assessment.operating_months,
                        "fixed_asset_value": assessment.fixed_asset_value,
                        "inventory_purchases": assessment.inventory_purchases,
                        "operating_expenses": assessment.operating_expenses,
                        "sales": assessment.sales,
                    })
        challenge_rows = [{
            "report_id": report.report_id,
            "business_id": report.business_id,
            "assessment_period": report.assessment_period,
            "challenge_codes": ";".join(map(str, report.challenge_codes)),
            "other_description": report.other_description,
        } for report in challenge_reports]
        return {
            "Households": pd.DataFrame(household_rows),
            "Businesses": pd.DataFrame(business_rows),
            "Business_Assessments": pd.DataFrame(assessment_rows),
            "Business_Challenges": pd.DataFrame(challenge_rows),
        }

    @classmethod
    def to_excel_bytes(cls, households, challenge_reports) -> bytes:
        """Return a multi-sheet Excel workbook as bytes."""
        sheets = cls.to_dataframes(households, challenge_reports)
        output = BytesIO()
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            for sheet_name, frame in sheets.items():
                frame.to_excel(writer, sheet_name=sheet_name, index=False)
        output.seek(0)
        return output.getvalue()

    @staticmethod
    def from_dataframe(data: pd.DataFrame, household_data: pd.DataFrame | None = None):
        """Validate a flat assessment table and rebuild domain objects."""
        frame = DataLoaderStandardizer.standardize(data)
        validation = DataValidator().validate(frame)
        if not validation["valid"]:
            raise ValueError("Uploaded data failed validation: " + "; ".join(validation["errors"][:10]))

        required = ["assessment_year"]
        missing = [column for column in required if column not in frame.columns]
        if missing:
            raise ValueError(f"Missing required columns: {missing}")

        households_by_id = {}
        if household_data is not None and not household_data.empty:
            household_frame = DataLoaderStandardizer.standardize(household_data)
            if "household_id" not in household_frame.columns:
                raise ValueError("Households sheet must contain household_id.")
            for household_id in household_frame["household_id"].dropna().astype(str):
                household_id = household_id.strip()
                if household_id:
                    households_by_id.setdefault(household_id, Household(household_id))
        businesses_by_id = {}
        for row in frame.to_dict("records"):
            hid, bid = str(row["household_id"]).strip(), str(row["business_id"]).strip()
            year = pd.to_numeric(row["assessment_year"], errors="coerce")
            if pd.isna(year) or int(year) < 1900:
                raise ValueError(f"Invalid assessment_year for business {bid}.")
            if bid in businesses_by_id and businesses_by_id[bid][0] != hid:
                raise ValueError(f"Business {bid} is assigned to more than one household.")
            metadata = (hid, str(row["business_type"]).strip(), int(row["start_year"]),
                        str(row.get("capital_source", "Not specified") or "Not specified"))
            if bid not in businesses_by_id:
                household = households_by_id.setdefault(hid, Household(hid))
                business = Business(bid, metadata[1], metadata[2], metadata[3])
                household.add_business(business)
                businesses_by_id[bid] = (hid, business)
            else:
                business = businesses_by_id[bid][1]
                if (business.business_type, business.start_year) != (metadata[1], metadata[2]):
                    raise ValueError(f"Inconsistent business details for {bid}.")
            values = {}
            for col in ("fixed_asset_value", "inventory_purchases", "operating_expenses", "sales"):
                value = pd.to_numeric(row[col], errors="coerce")
                values[col] = None if pd.isna(value) else float(value)
            assessment = BusinessAssessment(
                assessment_period=str(row["assessment_period"]).strip(),
                assessment_year=int(year),
                operating_months=int(row["operating_months"]),
                **values,
            )
            business.add_assessment(assessment)

        reports = []
        if "challenge_codes" in frame.columns:
            seen = set()
            for row in frame.to_dict("records"):
                raw_codes = row.get("challenge_codes")
                key = (str(row["business_id"]), str(row["assessment_period"]))
                if key in seen:
                    continue
                seen.add(key)
                codes = ([] if pd.isna(raw_codes) else
                         [int(code) for code in str(raw_codes).replace(",", ";").split(";") if code.strip()])
                reports.append(BusinessChallengeReport(
                    report_id=f"UPLOAD-{len(reports)+1:06d}",
                    business_id=key[0], assessment_period=key[1],
                    challenge_codes=codes,
                    other_description=row.get("other_description")
                ))
        return list(households_by_id.values()), reports, validation


class DataLoaderStandardizer:
    """Keep uploaded column normalisation consistent with DataLoader."""
    @staticmethod
    def standardize(data):
        result = data.copy()
        result.columns = (result.columns.astype(str).str.strip().str.lower()
                          .str.replace(" ", "_", regex=False))
        return result
