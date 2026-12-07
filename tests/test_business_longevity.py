import pytest

from src.analytics.business_longevity import BusinessLongevityAnalyzer


def test_calculate_business_age():
    age = BusinessLongevityAnalyzer.calculate_business_age(2022, 2026)
    assert age == 4


def test_startup_classification():
    assert BusinessLongevityAnalyzer.classify_longevity(1) == "Startup"


def test_maturing_classification():
    assert BusinessLongevityAnalyzer.classify_longevity(3) == "Maturing"


def test_established_classification():
    assert BusinessLongevityAnalyzer.classify_longevity(5) == "Established"


def test_negative_business_age():
    with pytest.raises(ValueError):
        BusinessLongevityAnalyzer.classify_longevity(-1)


def test_assessment_before_start_year():
    with pytest.raises(ValueError):
        BusinessLongevityAnalyzer.calculate_business_age(2025, 2024)


def test_assess_business_longevity():
    result = BusinessLongevityAnalyzer.assess_business_longevity(2023, 2026)

    assert result["business_age"] == 3
    assert result["longevity_category"] == "Maturing"

# python -m pytest tests/test_business_longevity.py -v