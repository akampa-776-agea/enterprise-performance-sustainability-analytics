import pytest

from src.models.business_challenge import BusinessChallengeReport


def test_multiple_challenges():
    report = BusinessChallengeReport(
        report_id="R001",
        business_id="B001",
        assessment_period="Baseline",
        challenge_codes=[1, 4, 6]
    )

    assert report.challenge_codes == (1, 4, 6)
    assert len(report.get_challenges()) == 3


def test_duplicate_challenges_not_added():
    report = BusinessChallengeReport(
        "R002", "B002", "Baseline", [1, 1, 4]
    )

    assert report.challenge_codes == (1, 4)


def test_invalid_challenge_code():
    report = BusinessChallengeReport(
        "R003", "B003", "Baseline"
    )

    with pytest.raises(ValueError):
        report.add_challenge(99)


def test_other_challenge_requires_description():
    report = BusinessChallengeReport(
        "R004", "B004", "Baseline",
        challenge_codes=[97]
    )

    assert report.validate_challenges() is False


def test_other_challenge_with_description():
    report = BusinessChallengeReport(
        "R005", "B005", "Graduation",
        challenge_codes=[97],
        other_description="Lack of business premises"
    )

    assert report.validate_challenges() is True


def test_remove_challenge():
    report = BusinessChallengeReport(
        "R006", "B006", "Baseline",
        challenge_codes=[1, 4, 6]
    )

    report.remove_challenge(4)

    assert report.challenge_codes == (1, 6)
# python -m pytest tests/test_business_challenge.py -v
