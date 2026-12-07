class BusinessLongevityAnalyzer:
    """
    Calculates business age and classifies enterprises
    according to their years of operation.
    """

    @staticmethod
    def calculate_business_age(start_year: int, assessment_year: int) -> int:
        """Calculate business age at the time of assessment."""

        if assessment_year < start_year:
            raise ValueError(
                "Assessment year cannot be earlier than business start year."
            )

        return assessment_year - start_year

    @staticmethod
    def classify_longevity(business_age: int) -> str:
        """Classify a business based on its age."""

        if business_age < 0:
            raise ValueError("Business age cannot be negative.")

        if business_age < 2:
            return "Startup"
        elif business_age <= 4:
            return "Maturing"
        else:
            return "Established"

    @classmethod
    def assess_business_longevity(
        cls, start_year: int, assessment_year: int
    ) -> dict:
        """Calculate business age and return its longevity category."""

        age = cls.calculate_business_age(start_year, assessment_year)

        return {
            "business_age": age,
            "longevity_category": cls.classify_longevity(age)
        }