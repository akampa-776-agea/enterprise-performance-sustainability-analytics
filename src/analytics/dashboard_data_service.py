
import pandas as pd

from src.analytics.monitoring_analytics import MonitoringAnalyticsEngine
from src.analytics.business_transition import BusinessTransitionAnalyzer
from src.analytics.business_challenge_analytics import BusinessChallengeAnalytics


class DashboardDataService:
    """
    Coordinates existing analytics components and prepares
    datasets required by the Streamlit dashboard.
    """

    def __init__(self):
        self.monitoring_engine = MonitoringAnalyticsEngine()
        self.transition_analyzer = BusinessTransitionAnalyzer()
        self.challenge_analytics = BusinessChallengeAnalytics()

    def prepare_dashboard_data(
        self,
        households: list,
        challenge_reports: list
    ) -> dict:
        """
        Prepare monitoring, financial, longevity, sector,
        challenge and transition datasets for the dashboard.
        """

        # 1. Generate monitoring data for both assessment periods
        baseline = self.monitoring_engine.generate_monitoring_data(
            households, "Baseline"
        )

        graduation = self.monitoring_engine.generate_monitoring_data(
            households, "Graduation"
        )

        # 2. Combine enterprise records across assessment periods
        baseline_data = baseline["enterprise_data"].copy()
        graduation_data = graduation["enterprise_data"].copy()

        baseline_data["assessment_period"] = "Baseline"
        graduation_data["assessment_period"] = "Graduation"

        enterprise_data = pd.concat(
            [baseline_data, graduation_data],
            ignore_index=True
        )

        # 3. Calculate estimated monthly profit margin
        if not enterprise_data.empty:
            enterprise_data["mean_profit_margin"] = enterprise_data.apply(
                lambda row: (
                    (row["estimated_monthly_operating_surplus"]
                     / row["monthly_sales"]) * 100
                    if pd.notna(row["estimated_monthly_operating_surplus"])
                    and pd.notna(row["monthly_sales"])
                    and row["monthly_sales"] > 0
                    else None
                ),
                axis=1
            )
        else:
            enterprise_data["mean_profit_margin"] = pd.Series(dtype=float)

        # 4. Prepare financial performance data
        financial_data = (
            enterprise_data.groupby("assessment_period", as_index=False)
            .agg(
                monthly_sales=("monthly_sales", "mean"),
                estimated_monthly_operating_surplus=(
                    "estimated_monthly_operating_surplus", "mean"
                )
            )
            if not enterprise_data.empty
            else pd.DataFrame(columns=[
                "assessment_period",
                "monthly_sales",
                "estimated_monthly_operating_surplus"
            ])
        )

        # 5. Prepare sector performance data
        sector_data = (
            enterprise_data.groupby("sector", as_index=False)
            .agg(
                monthly_sales=("monthly_sales", "mean"),
                estimated_monthly_operating_surplus=(
                    "estimated_monthly_operating_surplus", "mean"
                )
            )
            if not enterprise_data.empty
            else pd.DataFrame(columns=[
                "sector",
                "monthly_sales",
                "estimated_monthly_operating_surplus"
            ])
        )

        # 6. Prepare business longevity and household participation
        longevity_records = []

        if not enterprise_data.empty:
            for category, group in enterprise_data.groupby(
                "longevity_category"
            ):
                participating_households = group[
                    "household_id"
                ].nunique()

                total_households = len(households)

                participation_rate = (
                    participating_households / total_households * 100
                    if total_households > 0 else 0
                )

                valid_margins = group["mean_profit_margin"].dropna()

                mean_margin = (
                    valid_margins.mean()
                    if not valid_margins.empty else None
                )

                longevity_records.append({
                    "longevity_category": category,
                    "household_participation_rate": round(
                        participation_rate, 2
                    ),
                    "mean_profit_margin": (
                        round(mean_margin, 2)
                        if mean_margin is not None else None
                    )
                })

        longevity_data = pd.DataFrame(
            longevity_records,
            columns=[
                "longevity_category",
                "household_participation_rate",
                "mean_profit_margin"
            ]
        )

        # 7. Prepare business challenge data
        challenge_frequency = (
            self.challenge_analytics.analyze_challenge_frequency(
                challenge_reports
            )
        )

        challenge_sector = (
            self.challenge_analytics.analyze_challenges_by_sector(
                challenge_reports, households
            )
        )

        challenge_performance = (
            self.challenge_analytics.analyze_challenges_and_performance(
                challenge_reports, households
            )
        )

        # 8. Prepare business transition data
        transitions = self.transition_analyzer.analyze_transitions(
            households
        )

        performance_transition_data = pd.DataFrame(
            [
                {
                    "performance_direction": category,
                    "frequency": frequency
                }
                for category, frequency in
                transitions["performance_transition_summary"].items()
            ]
        )

        return {
            "baseline_monitoring": baseline,
            "graduation_monitoring": graduation,
            "enterprise_data": enterprise_data,
            "financial_data": financial_data,
            "sector_data": sector_data,
            "longevity_data": longevity_data,
            "challenge_frequency": challenge_frequency,
            "challenge_sector": challenge_sector,
            "challenge_performance": challenge_performance,
            "household_transitions": pd.DataFrame(
                transitions["household_transitions"]
            ),
            "business_transitions": pd.DataFrame(
                transitions["business_transitions"]
            ),
            "performance_transition_data": performance_transition_data
        }
