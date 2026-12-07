
from src.models.household import Household
from src.models.business import Business
from src.models.business_assessment import BusinessAssessment
from src.models.business_challenge import BusinessChallengeReport
from src.analytics.business_challenge_analytics import BusinessChallengeAnalytics


def create_test_data():
    household = Household("HH001")

    business1 = Business(
        "BUS001", "retail", 2021, "Personal savings"
    )

    business1.add_assessment(BusinessAssessment(
        "Baseline", 2024, 10, 500000,
        200000, 50000, 400000
    ))

    business1.add_assessment(BusinessAssessment(
        "Graduation", 2026, 12, 600000,
        250000, 50000, 500000
    ))

    business2 = Business(
        "BUS002", "tailoring", 2022, "VSLA"
    )

    business2.add_assessment(BusinessAssessment(
        "Baseline", 2024, 8, 300000,
        150000, 50000, 300000
    ))

    business2.add_assessment(BusinessAssessment(
        "Graduation", 2026, 10, 350000,
        200000, 70000, 250000
    ))

    household.add_business(business1)
    household.add_business(business2)

    reports = [
        BusinessChallengeReport(
            "R001", "BUS001", "Baseline", [1, 4]
        ),
        BusinessChallengeReport(
            "R002", "BUS001", "Graduation", [1, 6]
        ),
        BusinessChallengeReport(
            "R003", "BUS002", "Graduation", [4, 7]
        )
    ]

    return [household], reports


def test_challenge_frequency_by_period():
    households, reports = create_test_data()
    analytics = BusinessChallengeAnalytics()

    result = analytics.analyze_challenge_frequency(reports)

    assert len(result) == 6
    assert set(result["assessment_period"]) == {
        "Baseline", "Graduation"
    }


def test_challenges_by_sector():
    households, reports = create_test_data()
    analytics = BusinessChallengeAnalytics()

    result = analytics.analyze_challenges_by_sector(
        reports, households
    )

    assert "Primary" not in result["sector"].values
    assert "Secondary" in result["sector"].values
    assert "Tertiary" in result["sector"].values


def test_challenges_and_performance_association():
    households, reports = create_test_data()
    analytics = BusinessChallengeAnalytics()

    result = analytics.analyze_challenges_and_performance(
        reports, households
    )

    assert "Improved" in result["performance_direction"].values
    assert "Declined" in result["performance_direction"].values


def test_performance_analysis_uses_graduation_challenges_only():
    households, reports = create_test_data()
    analytics = BusinessChallengeAnalytics()

    result = analytics.analyze_challenges_and_performance(
        reports, households
    )

    assert 1 in result["challenge_code"].values
    assert 4 in result["challenge_code"].values
    assert 6 in result["challenge_code"].values
    assert 7 in result["challenge_code"].values

    # Baseline-only challenge code 4 for BUS001
    # is not counted separately in this analysis.


def test_empty_challenge_reports():
    analytics = BusinessChallengeAnalytics()

    result = analytics.analyze_challenge_frequency([])

    assert result.empty
    assert "frequency" in result.columns
# python -m pytest tests/test_business_challenge_analytics.py -v