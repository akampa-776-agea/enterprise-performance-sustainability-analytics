import pytest

from src.models.business_assessment import BusinessAssessment
from src.assessments.profitability_assessment import ProfitabilityAssessment


def test_positive_operating_surplus():
    assessment = BusinessAssessment(
        "Baseline", 2026, 12, 500000,
        200000, 50000, 400000
    )

    result = ProfitabilityAssessment().assess(assessment)

    assert result["estimated_monthly_operating_surplus"] == 150000
    assert result["estimated_monthly_profit_margin"] == 37.5
    assert result["status"] == "Complete"


def test_negative_operating_surplus():
    assessment = BusinessAssessment(
        "Baseline", 2026, 12, 500000,
        300000, 150000, 400000
    )

    result = ProfitabilityAssessment().assess(assessment)

    assert result["estimated_monthly_operating_surplus"] == -50000
    assert result["estimated_monthly_profit_margin"] == -12.5


def test_zero_sales():
    assessment = BusinessAssessment(
        "Baseline", 2026, 12, 500000,
        200000, 50000, 0
    )

    result = ProfitabilityAssessment().assess(assessment)

    assert result["estimated_monthly_operating_surplus"] == -250000
    assert result["estimated_monthly_profit_margin"] is None


def test_missing_financial_value():
    assessment = BusinessAssessment(
        "Baseline", 2026, 12, 500000,
        None, 50000, 400000
    )

    result = ProfitabilityAssessment().assess(assessment)

    assert result["estimated_monthly_operating_surplus"] is None
    assert result["estimated_monthly_profit_margin"] is None
    assert result["status"] == "Incomplete financial data"

# python -m pytest tests/test_profitability_assessment.py -v
