from src.assessments.assessment_strategy import AssessmentStrategy


class ProfitabilityAssessment(AssessmentStrategy):
    """
    Calculates estimated monthly operating surplus
    and estimated monthly profit margin.
    """

    def assess(self, assessment) -> dict:
        sales = assessment.sales
        inventory_purchases = assessment.inventory_purchases
        operating_expenses = assessment.operating_expenses

        # Missing financial values should not be treated as zero.
        if any(
            value is None
            for value in [
                sales,
                inventory_purchases,
                operating_expenses
            ]
        ):
            return {
                "estimated_monthly_operating_surplus": None,
                "estimated_monthly_profit_margin": None,
                "status": "Incomplete financial data"
            }

        operating_surplus = (
            sales - inventory_purchases - operating_expenses
        )

        # Profit margin is undefined when sales are zero.
        profit_margin = (
            (operating_surplus / sales) * 100
            if sales > 0
            else None
        )

        return {
            "estimated_monthly_operating_surplus": round(
                operating_surplus, 2
            ),
            "estimated_monthly_profit_margin": (
                round(profit_margin, 2)
                if profit_margin is not None
                else None
            ),
            "status": "Complete"
        }