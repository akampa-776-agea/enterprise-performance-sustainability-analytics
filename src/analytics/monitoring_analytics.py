import pandas as pd

from src.analytics.business_classification import BusinessClassification
from src.analytics.business_longevity import BusinessLongevityAnalyzer


class MonitoringAnalyticsEngine:
    """
    Calculates household and enterprise participation
    and monitors business performance by sector
    and business longevity.
    """

    FINANCIAL_METRICS = [
        "monthly_sales",
        "estimated_monthly_operating_surplus"
    ]

    def generate_monitoring_data(
        self,
        households: list,
        assessment_period: str
    ) -> dict:

        if assessment_period not in {"Baseline", "Graduation"}:
            raise ValueError("Invalid assessment period.")

        enterprise_records = []
        household_records = []

        total_households = len(households)
        participating_households = 0

        for household in households:

            businesses = household.get_businesses()

            if businesses:
                participating_households += 1

            household_business_records = []

            for business in businesses:

                assessment = business.get_assessment(
                    assessment_period
                )

                if assessment is None:
                    continue

                sector = BusinessClassification.classify_business(
                    business.business_type
                )

                longevity = (
                    BusinessLongevityAnalyzer.assess_business_longevity(
                        business.start_year,
                        assessment.assessment_year
                    )
                )

                sales = assessment.sales
                purchases = assessment.inventory_purchases
                expenses = assessment.operating_expenses

                operating_surplus = None

                if all(
                    value is not None
                    for value in [sales, purchases, expenses]
                ):
                    operating_surplus = (
                        sales - purchases - expenses
                    )

                record = {
                    "household_id": household.household_id,
                    "business_id": business.business_id,
                    "business_type": business.business_type,
                    "sector": sector,
                    "business_age": longevity["business_age"],
                    "longevity_category": longevity[
                        "longevity_category"
                    ],
                    "monthly_sales": sales,
                    "estimated_monthly_operating_surplus": (
                        operating_surplus
                    )
                }

                enterprise_records.append(record)
                household_business_records.append(record)

            # Household-level averages across its valid businesses.
            if household_business_records:

                household_summary = {
                    "household_id": household.household_id
                }

                for metric in self.FINANCIAL_METRICS:

                    values = [
                        record[metric]
                        for record in household_business_records
                        if record[metric] is not None
                    ]

                    household_summary[metric] = (
                        sum(values) / len(values)
                        if values else None
                    )

                household_records.append(household_summary)

        enterprise_data = pd.DataFrame(enterprise_records)
        household_data = pd.DataFrame(household_records)

        # Overall participation indicators.
        participation_rate = (
            participating_households / total_households * 100
            if total_households > 0 else 0
        )

        # Enterprise-level financial summaries.
        enterprise_summary = self._calculate_summary(
            enterprise_data
        )

        # Household-level financial summaries.
        household_summary = self._calculate_summary(
            household_data
        )

        # Sector and longevity summaries.
        sector_summary = self._group_summary(
            enterprise_data, "sector"
        )

        longevity_summary = self._group_summary(
            enterprise_data, "longevity_category"
        )

        return {
            "assessment_period": assessment_period,
            "total_households": total_households,
            "participating_households": participating_households,
            "household_participation_rate": round(
                participation_rate, 2
            ),
            "total_enterprises": len(enterprise_data),
            "enterprise_summary": enterprise_summary,
            "household_summary": household_summary,
            "sector_summary": sector_summary,
            "longevity_summary": longevity_summary,
            "enterprise_data": enterprise_data,
            "household_data": household_data
        }

    def _calculate_summary(self, data: pd.DataFrame) -> dict:
        """Calculate mean and median for financial indicators."""

        summary = {}

        for metric in self.FINANCIAL_METRICS:

            if metric not in data.columns:
                summary[metric] = {
                    "mean": None,
                    "median": None,
                    "valid_records": 0
                }
                continue

            values = pd.to_numeric(
                data[metric], errors="coerce"
            ).dropna()

            summary[metric] = {
                "mean": round(values.mean(), 2) if not values.empty else None,
                "median": round(values.median(), 2) if not values.empty else None,
                "valid_records": len(values)
            }

        return summary

    def _group_summary(
        self,
        data: pd.DataFrame,
        group_column: str
    ) -> dict:

        if data.empty:
            return {}

        results = {}

        for group_name, group_data in data.groupby(group_column):

            results[group_name] = {
                "enterprise_count": len(group_data),
                "unique_households": group_data[
                    "household_id"
                ].nunique(),
                "financial_summary": self._calculate_summary(
                    group_data
                )
            }

        return results