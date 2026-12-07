
from src.models.household import Household
from src.models.business import Business
from src.models.business_assessment import BusinessAssessment
from src.models.business_challenge import BusinessChallengeReport

from src.analytics.dashboard_data_service import DashboardDataService


def create_test_data():
    household = Household("HH001")

    business = Business(
        "BUS001", "retail", 2021, "Personal savings"
    )

    business.add_assessment(BusinessAssessment(
        "Baseline", 2024, 10, 500000,
        200000, 50000, 400000
    ))

    business.add_assessment(BusinessAssessment(
        "Graduation", 2026, 12, 600000,
        250000, 50000, 500000
    ))

    household.add_business(business)

    challenge_reports = [
        BusinessChallengeReport(
            "R001", "BUS001", "Baseline", [1, 4]
        ),
        BusinessChallengeReport(
            "R002", "BUS001", "Graduation", [1, 6]
        )
    ]

    return [household], challenge_reports


def test_dashboard_data_service_returns_all_datasets():
    households, reports = create_test_data()
    service = DashboardDataService()

    result = service.prepare_dashboard_data(households, reports)

    expected_keys = {
        "baseline_monitoring",
        "graduation_monitoring",
        "enterprise_data",
        "financial_data",
        "sector_data",
        "longevity_data",
        "challenge_frequency",
        "challenge_sector",
        "challenge_performance",
        "household_transitions",
        "business_transitions",
        "performance_transition_data"
    }

    assert expected_keys.issubset(result.keys())


def test_enterprise_data_contains_both_periods():
    households, reports = create_test_data()
    service = DashboardDataService()

    result = service.prepare_dashboard_data(households, reports)

    assert len(result["enterprise_data"]) == 2

    assert set(
        result["enterprise_data"]["assessment_period"]
    ) == {"Baseline", "Graduation"}


def test_financial_data_contains_both_periods():
    households, reports = create_test_data()
    service = DashboardDataService()

    result = service.prepare_dashboard_data(households, reports)

    assert len(result["financial_data"]) == 2

    assert "monthly_sales" in result["financial_data"].columns
    assert "estimated_monthly_operating_surplus" in (
        result["financial_data"].columns
    )


def test_challenge_data_is_prepared():
    households, reports = create_test_data()
    service = DashboardDataService()

    result = service.prepare_dashboard_data(households, reports)

    assert not result["challenge_frequency"].empty
    assert not result["challenge_sector"].empty
    assert not result["challenge_performance"].empty


def test_business_transition_data_is_prepared():
    households, reports = create_test_data()
    service = DashboardDataService()

    result = service.prepare_dashboard_data(households, reports)

    assert len(result["business_transitions"]) == 1
    assert len(result["household_transitions"]) == 1

    assert (
        result["business_transitions"].iloc[0]["presence"]
        == "Present in both"
    )
# python -m pytest tests/test_dashboard_data_service.py -v