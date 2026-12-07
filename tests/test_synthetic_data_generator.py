from src.data_management.synthetic_data_generator import (
    SyntheticDataGenerator
)


def test_generate_1000_households():
    generator = SyntheticDataGenerator(seed=42)

    data = generator.generate_dataset()

    assert len(data["households"]) == 1000


def test_households_can_have_zero_or_more_businesses():
    generator = SyntheticDataGenerator(seed=42)

    data = generator.generate_dataset()

    for household in data["households"]:
        assert household.get_business_count() in [0, 1, 2]


def test_businesses_have_two_assessments():
    generator = SyntheticDataGenerator(seed=42)

    data = generator.generate_dataset()

    for household in data["households"]:
        for business in household.businesses:
            assert len(business.assessments) == 2

            assert business.get_assessment("Baseline") is not None
            assert business.get_assessment("Graduation") is not None


def test_challenge_reports_are_generated():
    generator = SyntheticDataGenerator(seed=42)

    data = generator.generate_dataset()

    assert len(data["challenge_reports"]) > 0

    for report in data["challenge_reports"]:
        assert report.validate_challenges() is True


def test_generator_is_reproducible():
    generator1 = SyntheticDataGenerator(seed=42)
    generator2 = SyntheticDataGenerator(seed=42)

    data1 = generator1.generate_dataset()
    data2 = generator2.generate_dataset()

    assert len(data1["households"]) == len(data2["households"])

    assert (
        data1["households"][0].get_business_count()
        == data2["households"][0].get_business_count()
    )

    assert (
        data1["challenge_reports"][0].challenge_codes
        == data2["challenge_reports"][0].challenge_codes
    )