
import pandas as pd
import pytest
import plotly.graph_objects as go

from src.visualization.visualization_manager import VisualizationManager


def test_financial_performance_chart():
    data = pd.DataFrame({
        "assessment_period": ["Baseline", "Graduation"],
        "monthly_sales": [300000, 500000],
        "estimated_monthly_operating_surplus": [100000, 200000]
    })

    figure = VisualizationManager.financial_performance_chart(data)

    assert isinstance(figure, go.Figure)
    assert len(figure.data) == 2


def test_business_longevity_chart():
    data = pd.DataFrame({
        "longevity_category": ["Startup", "Maturing", "Established"],
        "household_participation_rate": [20, 35, 45],
        "mean_profit_margin": [10, 15, 20]
    })

    figure = VisualizationManager.business_longevity_chart(data)

    assert isinstance(figure, go.Figure)
    assert len(figure.data) == 2


def test_sector_performance_chart():
    data = pd.DataFrame({
        "sector": ["Primary", "Secondary", "Tertiary"],
        "monthly_sales": [300000, 400000, 500000],
        "estimated_monthly_operating_surplus": [50000, 100000, 150000]
    })

    figure = VisualizationManager.sector_performance_chart(data)

    assert isinstance(figure, go.Figure)
    assert len(figure.data) == 2


def test_business_challenges_chart():
    data = pd.DataFrame({
        "assessment_period": ["Baseline", "Graduation"],
        "challenge": ["Poor bookkeeping", "Poor bookkeeping"],
        "frequency": [40, 25]
    })

    figure = VisualizationManager.business_challenges_chart(data)

    assert isinstance(figure, go.Figure)
    assert len(figure.data) > 0


def test_performance_transition_chart():
    data = pd.DataFrame({
        "performance_direction": ["Improved", "Declined", "Unchanged"],
        "frequency": [40, 20, 10]
    })

    figure = VisualizationManager.performance_transition_chart(data)

    assert isinstance(figure, go.Figure)
    assert len(figure.data) > 0


def test_financial_chart_rejects_missing_columns():
    data = pd.DataFrame({"assessment_period": ["Baseline"]})

    with pytest.raises(ValueError):
        VisualizationManager.financial_performance_chart(data)
# python -m pytest tests/test_visualization_manager.py -v