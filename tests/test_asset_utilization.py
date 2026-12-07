from src.models.business_assessment import BusinessAssessment
from src.assessments.asset_utilization_assessment import (
    AssetUtilizationAssessment
)


def test_normal_asset_utilization():
    assessment = BusinessAssessment(
        "Baseline", 2026, 12, 300000,
        200000, 50000, 600000
    )

    result = AssetUtilizationAssessment().assess(assessment)

    assert result["asset_utilization"] == 2.0
    assert result["status"] == "Complete"


def test_zero_fixed_asset_value():
    assessment = BusinessAssessment(
        "Baseline", 2026, 12, 0,
        200000, 50000, 600000
    )

    result = AssetUtilizationAssessment().assess(assessment)

    assert result["asset_utilization"] is None
    assert result["status"] == "Zero fixed asset value"


def test_missing_sales():
    assessment = BusinessAssessment(
        "Baseline", 2026, 12, 300000,
        200000, 50000, None
    )

    result = AssetUtilizationAssessment().assess(assessment)

    assert result["asset_utilization"] is None
    assert result["status"] == "Incomplete financial data"


def test_missing_fixed_asset_value():
    assessment = BusinessAssessment(
        "Baseline", 2026, 12, None,
        200000, 50000, 600000
    )

    result = AssetUtilizationAssessment().assess(assessment)

    assert result["asset_utilization"] is None
    assert result["status"] == "Incomplete financial data"