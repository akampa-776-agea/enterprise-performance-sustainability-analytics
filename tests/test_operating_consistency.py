import pytest

from src.models.business_assessment import BusinessAssessment
from src.assessments.operating_consistency_assessment import (
    OperatingConsistencyAssessment
)


def test_full_year_operation():
    assessment = BusinessAssessment(
        "Baseline", 2026, 12, 500000,
        200000, 50000, 400000
    )

    result = OperatingConsistencyAssessment().assess(assessment)

    assert result["operating_consistency"] == 100.0


def test_partial_year_operation():
    assessment = BusinessAssessment(
        "Baseline", 2026, 9, 500000,
        200000, 50000, 400000
    )

    result = OperatingConsistencyAssessment().assess(assessment)

    assert result["operating_consistency"] == 75.0


def test_zero_months_operation():
    assessment = BusinessAssessment(
        "Baseline", 2026, 0, 500000,
        200000, 50000, 400000
    )

    result = OperatingConsistencyAssessment().assess(assessment)

    assert result["operating_consistency"] == 0.0


def test_invalid_operating_months():
    assessment = BusinessAssessment(
        "Baseline", 2026, 13, 500000,
        200000, 50000, 400000
    )

    with pytest.raises(ValueError):
        OperatingConsistencyAssessment().assess(assessment)