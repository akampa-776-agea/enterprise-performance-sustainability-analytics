
import pandas as pd

from src.analytics.business_classification import BusinessClassification


class BusinessChallengeAnalytics:
    """
    Analyses owner-reported business challenges across assessment periods,
    business sectors and enterprise performance transitions.

    Findings describe associations, not causal relationships.
    """

    def analyze_challenge_frequency(self, challenge_reports: list) -> pd.DataFrame:
        """Count reported challenges by assessment period."""

        records = []

        for report in challenge_reports:
            for code in report.challenge_codes:
                records.append({
                    "assessment_period": report.assessment_period,
                    "challenge_code": code,
                    "challenge": report.CHALLENGE_CODES[code]
                })

        columns = ["assessment_period", "challenge_code", "challenge", "frequency"]

        if not records:
            return pd.DataFrame(columns=columns)

        data = pd.DataFrame(records)

        summary = (
            data.groupby(
                ["assessment_period", "challenge_code", "challenge"]
            )
            .size()
            .reset_index(name="frequency")
            .sort_values(
                ["assessment_period", "frequency"],
                ascending=[True, False]
            )
            .reset_index(drop=True)
        )

        return summary

    def analyze_challenges_by_sector(
        self,
        challenge_reports: list,
        households: list
    ) -> pd.DataFrame:
        """Summarise reported challenges by business sector."""

        business_sectors = {}

        for household in households:
            for business in household.get_businesses():
                business_sectors[business.business_id] = (
                    BusinessClassification.classify_business(
                        business.business_type
                    )
                )

        records = []

        for report in challenge_reports:
            sector = business_sectors.get(
                report.business_id, "Unclassified"
            )

            for code in report.challenge_codes:
                records.append({
                    "assessment_period": report.assessment_period,
                    "sector": sector,
                    "challenge_code": code,
                    "challenge": report.CHALLENGE_CODES[code]
                })

        columns = [
            "assessment_period", "sector",
            "challenge_code", "challenge", "frequency"
        ]

        if not records:
            return pd.DataFrame(columns=columns)

        data = pd.DataFrame(records)

        summary = (
            data.groupby([
                "assessment_period",
                "sector",
                "challenge_code",
                "challenge"
            ])
            .size()
            .reset_index(name="frequency")
            .sort_values(
                ["assessment_period", "sector", "frequency"],
                ascending=[True, True, False]
            )
            .reset_index(drop=True)
        )

        return summary

    def analyze_challenges_and_performance(
        self,
        challenge_reports: list,
        households: list
    ) -> pd.DataFrame:
        """
        Examine reported graduation-period challenges alongside
        baseline-to-graduation operating surplus changes.

        This analysis identifies associations and does not establish causes.
        """

        business_lookup = {}

        for household in households:
            for business in household.get_businesses():
                baseline = business.get_assessment("Baseline")
                graduation = business.get_assessment("Graduation")

                if baseline is None or graduation is None:
                    continue

                baseline_values = [
                    baseline.sales,
                    baseline.inventory_purchases,
                    baseline.operating_expenses
                ]

                graduation_values = [
                    graduation.sales,
                    graduation.inventory_purchases,
                    graduation.operating_expenses
                ]

                if (
                    any(value is None for value in baseline_values)
                    or any(value is None for value in graduation_values)
                ):
                    continue

                baseline_surplus = (
                    baseline.sales
                    - baseline.inventory_purchases
                    - baseline.operating_expenses
                )

                graduation_surplus = (
                    graduation.sales
                    - graduation.inventory_purchases
                    - graduation.operating_expenses
                )

                change = graduation_surplus - baseline_surplus

                if change > 0:
                    direction = "Improved"
                elif change < 0:
                    direction = "Declined"
                else:
                    direction = "Unchanged"

                business_lookup[business.business_id] = direction

        records = []

        for report in challenge_reports:
            if report.assessment_period != "Graduation":
                continue

            direction = business_lookup.get(report.business_id)

            if direction is None:
                continue

            for code in report.challenge_codes:
                records.append({
                    "challenge_code": code,
                    "challenge": report.CHALLENGE_CODES[code],
                    "performance_direction": direction
                })

        columns = [
            "challenge_code", "challenge",
            "performance_direction", "frequency"
        ]

        if not records:
            return pd.DataFrame(columns=columns)

        data = pd.DataFrame(records)

        summary = (
            data.groupby([
                "challenge_code",
                "challenge",
                "performance_direction"
            ])
            .size()
            .reset_index(name="frequency")
            .sort_values(
                ["challenge_code", "performance_direction"]
            )
            .reset_index(drop=True)
        )

        return summary
