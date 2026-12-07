
from datetime import datetime
from numbers import Real


class BusinessAssessment:
    """
    Stores financial and operational information
    for a business during a specific assessment period.

    Financial values are measured monthly in UGX.
    Fixed asset value represents the replacement value
    at the time of assessment.
    """

    VALID_PERIODS = {"Baseline", "Graduation"}

    def __init__(
        self,
        assessment_period: str,
        assessment_year: int,
        operating_months: int,
        fixed_asset_value: float | None,
        inventory_purchases: float | None,
        operating_expenses: float | None,
        sales: float | None
    ):

        self._assessment_period = assessment_period
        self._assessment_year = assessment_year
        self._operating_months = operating_months
        self._fixed_asset_value = fixed_asset_value
        self._inventory_purchases = inventory_purchases
        self._operating_expenses = operating_expenses
        self._sales = sales

    @property
    def assessment_period(self) -> str:
        return self._assessment_period

    @property
    def assessment_year(self) -> int:
        return self._assessment_year

    @property
    def operating_months(self) -> int:
        return self._operating_months

    @property
    def fixed_asset_value(self) -> float | None:
        return self._fixed_asset_value

    @property
    def inventory_purchases(self) -> float | None:
        return self._inventory_purchases

    @property
    def operating_expenses(self) -> float | None:
        return self._operating_expenses

    @property
    def sales(self) -> float | None:
        return self._sales

    def validate_period(self) -> bool:
        """Check whether the assessment period is valid."""
        return self._assessment_period in self.VALID_PERIODS

    def get_financial_values(self) -> dict:
        """Return the financial values for analysis."""
        return {
            "sales": self._sales,
            "inventory_purchases": self._inventory_purchases,
            "operating_expenses": self._operating_expenses,
            "fixed_asset_value": self._fixed_asset_value
        }

    def __repr__(self) -> str:
        return (
            f"BusinessAssessment("
            f"period={self._assessment_period!r}, "
            f"year={self._assessment_year}, "
            f"sales={self._sales})"
        )
