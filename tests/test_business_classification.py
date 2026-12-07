import pytest

from src.analytics.business_classification import BusinessClassification


def test_primary_sector_classification():
    assert BusinessClassification.classify_business("Crop Farming") == "Primary"


def test_secondary_sector_classification():
    assert BusinessClassification.classify_business("Tailoring") == "Secondary"


def test_tertiary_sector_classification():
    assert BusinessClassification.classify_business("Mobile Money") == "Tertiary"


def test_unclassified_business():
    assert BusinessClassification.classify_business("Unknown Activity") == "Unclassified"


def test_empty_business_type():
    with pytest.raises(ValueError):
        BusinessClassification.classify_business("")


def test_business_types_list():
    business_types = BusinessClassification.get_available_business_types()

    assert "crop farming" in business_types
    assert "mobile money" in business_types

# python -m pytest tests/test_business_classification.py -v