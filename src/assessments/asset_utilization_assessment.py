from src.assessments.assessment_strategy import AssessmentStrategy


class AssetUtilizationAssessment(AssessmentStrategy):
    """
    Measures monthly sales relative to fixed asset
    replacement value.
    """

    def assess(self, assessment) -> dict:
        sales = assessment.sales
        fixed_asset_value = assessment.fixed_asset_value

        if sales is None or fixed_asset_value is None:
            return {
                "asset_utilization": None,
                "status": "Incomplete financial data"
            }

        if fixed_asset_value == 0:
            return {
                "asset_utilization": None,
                "status": "Zero fixed asset value"
            }

        utilization = sales / fixed_asset_value

        return {
            "asset_utilization": round(utilization, 2),
            "status": "Complete"
        }