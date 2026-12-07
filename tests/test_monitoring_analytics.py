from src.models.household import Household
from src.models.business import Business
from src.models.business_assessment import BusinessAssessment

from src.analytics.monitoring_analytics import MonitoringAnalyticsEngine


def create_test_households():
    households = []

    # Household 1: Two businesses
    household1 = Household("HH001")

    business1 = Business(
        "BUS001", "retail", 2022, "Personal savings"
    )

    business1.add_assessment(
        BusinessAssessment(
            "Baseline", 2024, 12, 300000,
            100000, 50000, 400000
        )
    )

    business2 = Business(
        "BUS002", "tailoring", 2023, "VSLA loan"
    )

    business2.add_assessment(
        BusinessAssessment(
            "Baseline", 2024, 10, 200000,
            50000, 30000, 200000
        )
    )

    household1.add_business(business1)
    household1.add_business(business2)

    households.append(household1)

    # Household 2: One business
    household2 = Household("HH002")

    business3 = Business(
        "BUS003", "crop farming", 2018, "Personal savings"
    )

    business3.add_assessment(
        BusinessAssessment(
            "Baseline", 2024, 12, 500000,
            200000, 50000, 500000
        )
    )

    household2.add_business(business3)

    households.append(household2)

    # Household 3: No business
    household3 = Household("HH003")
    households.append(household3)

    return households


def test_household_participation():
    engine = MonitoringAnalyticsEngine()

    result = engine.generate_monitoring_data(
        create_test_households(), "Baseline"
    )

    assert result["total_households"] == 3
    assert result["participating_households"] == 2
    assert result["household_participation_rate"] == 66.67


def test_enterprise_count():
    engine = MonitoringAnalyticsEngine()

    result = engine.generate_monitoring_data(
        create_test_households(), "Baseline"
    )

    assert result["total_enterprises"] == 3


def test_enterprise_financial_summary():
    engine = MonitoringAnalyticsEngine()

    result = engine.generate_monitoring_data(
        create_test_households(), "Baseline"
    )

    summary = result["enterprise_summary"]

    assert summary["monthly_sales"]["mean"] == 366666.67
    assert summary["monthly_sales"]["median"] == 400000

    assert (
        summary["estimated_monthly_operating_surplus"]["mean"]
        == 206666.67
    )


def test_household_financial_summary():
    engine = MonitoringAnalyticsEngine()

    result = engine.generate_monitoring_data(
        create_test_households(), "Baseline"
    )

    summary = result["household_summary"]

    assert summary["monthly_sales"]["mean"] == 400000
    assert summary["monthly_sales"]["median"] == 400000


def test_sector_and_longevity_summaries():
    engine = MonitoringAnalyticsEngine()

    result = engine.generate_monitoring_data(
        create_test_households(), "Baseline"
    )

    assert "Primary" in result["sector_summary"]
    assert "Secondary" in result["sector_summary"]
    assert "Tertiary" in result["sector_summary"]

    assert "Startup" in result["longevity_summary"]
    assert "Maturing" in result["longevity_summary"]
    assert "Established" in result["longevity_summary"]


def test_invalid_assessment_period():
    engine = MonitoringAnalyticsEngine()

    import pytest

    with pytest.raises(ValueError):
        engine.generate_monitoring_data(
            create_test_households(), "Midline"
        )
# python -m pytest tests/test_monitoring_analytics.py -v