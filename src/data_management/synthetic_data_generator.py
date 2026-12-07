
import random

from src.models.household import Household
from src.models.business import Business
from src.models.business_assessment import BusinessAssessment
from src.models.business_challenge import BusinessChallengeReport


class SyntheticDataGenerator:
    """
    Generates reproducible synthetic household enterprise data
    for baseline and graduation assessments.
    """

    BUSINESS_TYPES = [
        "crop farming",
        "livestock farming",
        "livestock trading",
        "poultry farming",
        "fishing",
        "food processing",
        "tailoring",
        "carpentry",
        "metal fabrication",
        "construction",
        "retail",
        "wholesale",
        "mobile money",
        "food vending",
        "transport",
        "salon",
        "restaurant",
        "other services"
    ]

    CAPITAL_SOURCES = [
        "Personal savings",
        "VSLA loan",
        "Family support",
        "Bank loan",
        "Business profits",
        "Other"
    ]

    def __init__(self, seed: int = 42):
        self._seed = seed
        self._random = random.Random(seed)
        self._challenge_reports = []

    @property
    def challenge_reports(self) -> tuple:
        return tuple(self._challenge_reports)

    def _generate_assessment(
        self,
        assessment_period: str,
        assessment_year: int
    ) -> BusinessAssessment:

        r = self._random

        return BusinessAssessment(
            assessment_period=assessment_period,
            assessment_year=assessment_year,
            operating_months=r.randint(3, 12),
            fixed_asset_value=round(
                r.uniform(100000, 3000000), 2
            ),
            inventory_purchases=round(
                r.uniform(50000, 1000000), 2
            ),
            operating_expenses=round(
                r.uniform(20000, 500000), 2
            ),
            sales=round(
                r.uniform(100000, 2500000), 2
            )
        )

    def _generate_challenge_report(
        self,
        business_id: str,
        assessment_period: str,
        report_number: int
    ) -> None:

        r = self._random

        challenge_codes = r.sample(
            list(BusinessChallengeReport.CHALLENGE_CODES.keys()),
            k=r.randint(0, 3)
        )

        other_description = None

        if 97 in challenge_codes:
            other_description = "Other reported business challenge"

        report = BusinessChallengeReport(
            report_id=f"CR{report_number:06d}",
            business_id=business_id,
            assessment_period=assessment_period,
            challenge_codes=challenge_codes,
            other_description=other_description
        )

        self._challenge_reports.append(report)

    def generate_dataset(
        self,
        number_of_households: int = 1000,
        baseline_year: int = 2024,
        graduation_year: int = 2026
    ) -> dict:
        """
        Generate synthetic household and enterprise data.

        Returns:
            Dictionary containing households and challenge reports.
        """

        if number_of_households <= 0:
            raise ValueError(
                "Number of households must be positive."
            )

        if graduation_year < baseline_year:
            raise ValueError(
                "Graduation year cannot be earlier than baseline year."
            )

        # Reset generator to ensure reproducibility
        self._random = random.Random(self._seed)
        self._challenge_reports = []

        households = []
        business_counter = 1
        report_counter = 1

        r = self._random

        for household_number in range(
            1, number_of_households + 1
        ):

            household = Household(
                household_id=f"HH{household_number:06d}"
            )

            # A household may have zero, one or two businesses
            number_of_businesses = r.choices(
                [0, 1, 2],
                weights=[0.20, 0.60, 0.20],
                k=1
            )[0]

            for _ in range(number_of_businesses):

                business_id = f"BUS{business_counter:06d}"
                business_counter += 1

                business_type = r.choice(self.BUSINESS_TYPES)

                start_year = r.randint(
                    baseline_year - 8,
                    baseline_year
                )

                capital_source = r.choice(
                    self.CAPITAL_SOURCES
                )

                business = Business(
                    business_id=business_id,
                    business_type=business_type,
                    start_year=start_year,
                    capital_source=capital_source
                )

                # Generate Baseline and Graduation assessments
                for period, year in [
                    ("Baseline", baseline_year),
                    ("Graduation", graduation_year)
                ]:

                    assessment = self._generate_assessment(
                        assessment_period=period,
                        assessment_year=year
                    )

                    business.add_assessment(assessment)

                    self._generate_challenge_report(
                        business_id=business_id,
                        assessment_period=period,
                        report_number=report_counter
                    )

                    report_counter += 1

                household.add_business(business)

            households.append(household)

        return {
            "households": households,
            "challenge_reports": self._challenge_reports
        }

    def generate_data(
        self,
        number_of_households: int = 1000,
        baseline_year: int = 2024,
        graduation_year: int = 2026
    ) -> dict:
        """
        Alternative method name retained for compatibility.
        """

        return self.generate_dataset(
            number_of_households=number_of_households,
            baseline_year=baseline_year,
            graduation_year=graduation_year
        )
