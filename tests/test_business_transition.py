import pytest

from src.models.household import Household
from src.models.business import Business
from src.models.business_assessment import BusinessAssessment

from src.analytics.business_transition import BusinessTransitionAnalyzer


def create_transition_households():

    households = []

    # Household 1: Maintained business participation
    household1 = Household("HH001")

    business1 = Business(
        "BUS001", "retail", 2021, "Personal savings"
    )

    business1.add_assessment(
        BusinessAssessment(
            "Baseline", 2024, 10, 300000,
            100000, 50000, 400000
        )
    )

    business1.add_assessment(
        BusinessAssessment(
            "Graduation", 2026, 12, 400000,
            120000, 60000, 600000
        )
    )

    household1.add_business(business1)
    households.append(household1)

    # Household 2: Graduation-only business
    household2 = Household("HH002")

    business2 = Business(
        "BUS002", "tailoring", 2023, "VSLA loan"
    )

    business2.add_assessment(
        BusinessAssessment(
            "Graduation", 2026, 9, 200000,
            50000, 30000, 200000
        )
    )

    household2.add_business(business2)
    households.append(household2)

    # Household 3: No business
    household3 = Household("HH003")
    households.append(household3)

    return households


def test_household_participation_transitions():
    result = BusinessTransitionAnalyzer().analyze_transitions(
        create_transition_households()
    )

    summary = result["household_transition_summary"]

    assert summary["Maintained participation"] == 1
    assert summary["Entered participation"] == 1
    assert summary["Remained non-participating"] == 1


def test_business_presence_transitions():
    result = BusinessTransitionAnalyzer().analyze_transitions(
        create_transition_households()
    )

    summary = result["business_presence_summary"]

    assert summary["Present in both"] == 1
    assert summary["Graduation only"] == 1


def test_improved_business_performance():
    result = BusinessTransitionAnalyzer().analyze_transitions(
        create_transition_households()
    )

    summary = result["performance_transition_summary"]

    assert summary["Improved"] == 1
    assert summary["Not comparable"] == 1


def test_surplus_change_calculation():
    result = BusinessTransitionAnalyzer().analyze_transitions(
        create_transition_households()
    )

    business = result["business_transitions"][0]

    # Baseline surplus = 250,000
    # Graduation surplus = 420,000
    # Absolute change = 170,000

    assert business["surplus_change"] == 170000


def test_longevity_transition():
    result = BusinessTransitionAnalyzer().analyze_transitions(
        create_transition_households()
    )

    business = result["business_transitions"][0]

    assert business["longevity_transition"] == "Maturing -> Established"


def test_missing_financial_data_not_comparable():

    households = create_transition_households()

    # Add a business with missing baseline financial data.
    household = Household("HH004")

    business = Business(
        "BUS004", "retail", 2020, "Personal savings"
    )

    business.add_assessment(
        BusinessAssessment(
            "Baseline", 2024, 12, 300000,
            None, 50000, 400000
        )
    )

    business.add_assessment(
        BusinessAssessment(
            "Graduation", 2026, 12, 400000,
            100000, 50000, 500000
        )
    )

    household.add_business(business)
    households.append(household)

    result = BusinessTransitionAnalyzer().analyze_transitions(
        households
    )

    business_result = next(
        record for record in result["business_transitions"]
        if record["business_id"] == "BUS004"
    )

    assert business_result["surplus_change"] is None
    assert business_result["performance_direction"] == "Not comparable"
# python -m pytest tests/test_business_transition.py -v