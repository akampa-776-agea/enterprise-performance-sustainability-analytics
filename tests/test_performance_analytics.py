import pytest

from src.models.business_assessment import BusinessAssessment
from src.analytics.performance_analytics import PerformanceAnalyticsEngine

from src.assessments.profitability_assessment import ProfitabilityAssessment
from src.assessments.operating_consistency_assessment import (
    OperatingConsistencyAssessment
)
from src.assessments.asset_utilization_assessment import (
    AssetUtilizationAssessment
)


def test_register_assessment_strategies():
    engine = PerformanceAnalyticsEngine()

    engine.register_strategy(ProfitabilityAssessment())
    engine.register_strategy(OperatingConsistencyAssessment())
    engine.register_strategy(AssetUtilizationAssessment())

    assert len(engine.strategies) == 3


def test_duplicate_strategy_rejected():
    engine = PerformanceAnalyticsEngine()

    strategy = ProfitabilityAssessment()
    engine.register_strategy(strategy)

    with pytest.raises(ValueError):
        engine.register_strategy(strategy)


def test_invalid_strategy_rejected():
    engine = PerformanceAnalyticsEngine()

    with pytest.raises(TypeError):
        engine.register_strategy("Not an assessment strategy")


def test_run_all_assessments():
    engine = PerformanceAnalyticsEngine()

    engine.register_strategy(ProfitabilityAssessment())
    engine.register_strategy(OperatingConsistencyAssessment())
    engine.register_strategy(AssetUtilizationAssessment())

    assessment = BusinessAssessment(
        "Baseline", 2026, 9, 300000,
        200000, 50000, 600000
    )

    results = engine.run_assessments(assessment)

    assert results["ProfitabilityAssessment"][
        "estimated_monthly_operating_surplus"
    ] == 350000

    assert results["OperatingConsistencyAssessment"][
        "operating_consistency"
    ] == 75.0

    assert results["AssetUtilizationAssessment"][
        "asset_utilization"
    ] == 2.0
# python -m pytest tests/test_performance_analytics.py -v