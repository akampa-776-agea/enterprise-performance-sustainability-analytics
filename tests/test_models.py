
from src.models.household import Household
from src.models.business import Business
from src.models.business_assessment import BusinessAssessment


def test_household_business_assessments():

    # Create a household
    household = Household("HH001")

    # Create a business
    business = Business(
        business_id="BUS001",
        business_type="Retail",
        start_year=2023,
        capital_source="Personal savings"
    )

    # Create baseline assessment
    baseline = BusinessAssessment(
        assessment_period="Baseline",
        assessment_year=2024,
        operating_months=8,
        fixed_asset_value=1000000,
        inventory_purchases=500000,
        operating_expenses=150000,
        sales=900000
    )

    # Create graduation assessment
    graduation = BusinessAssessment(
        assessment_period="Graduation",
        assessment_year=2026,
        operating_months=11,
        fixed_asset_value=1500000,
        inventory_purchases=700000,
        operating_expenses=200000,
        sales=1300000
    )

    # Connect the objects
    business.add_assessment(baseline)
    business.add_assessment(graduation)
    household.add_business(business)

    # Verify relationships
    assert household.get_business_count() == 1
    assert business.get_assessment("Baseline") is baseline
    assert business.get_assessment("Graduation") is graduation
    assert len(business.get_assessments()) == 2

    print("Household and business models tested successfully!")


def test_household_without_businesses():

    household = Household("HH002")

    assert household.get_business_count() == 0
    assert household.get_businesses() == ()


def test_duplicate_assessment_rejected():

    business = Business(
        "BUS002",
        "Food vending",
        2022,
        "Loan"
    )

    assessment = BusinessAssessment(
        "Baseline", 2024, 6,
        500000, 200000, 100000, 400000
    )

    business.add_assessment(assessment)

    try:
        business.add_assessment(assessment)
        assert False, "Duplicate assessment should be rejected."
    except ValueError:
        assert True
# python -m pytest tests/test_models.py -v