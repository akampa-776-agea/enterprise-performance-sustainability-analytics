from src.assessments.assessment_strategy import AssessmentStrategy


class OperatingConsistencyAssessment(AssessmentStrategy):
    """
    Measures the percentage of the previous 12 months
    during which a business operated.
    """

    def assess(self, assessment) -> dict:
        operating_months = assessment.operating_months

        if (
            not isinstance(operating_months, int)
            or isinstance(operating_months, bool)
            or not 0 <= operating_months <= 12
        ):
            raise ValueError(
                "Operating months must be an integer between 0 and 12."
            )

        consistency = (operating_months / 12) * 100

        return {
            "operating_consistency": round(consistency, 2),
            "status": "Complete"
        }