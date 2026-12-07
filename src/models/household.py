
from __future__ import annotations # allows Python to recognise the Business type annotation without requiring the class to be imported at runtime.
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .business import Business


class Household:
    """
    Represents a household participating in the enterprise assessment.

    A household can own zero or more businesses.
    """

    def __init__(self, household_id: str):
        if not household_id or not household_id.strip():
            raise ValueError("Household ID cannot be empty.")

        self._household_id = household_id.strip()
        self._businesses: list[Business] = []

    @property
    def household_id(self) -> str:
        return self._household_id

    @property
    def businesses(self) -> tuple:
        return tuple(self._businesses)

    def add_business(self, business: Business) -> None:
        """Add a business to the household."""

        if any(
            existing.business_id == business.business_id
            for existing in self._businesses
        ):
            raise ValueError(
                f"Business {business.business_id} already exists "
                f"in household {self._household_id}."
            )

        self._businesses.append(business)

    def get_businesses(self) -> tuple:
        """Return all businesses belonging to the household."""
        return tuple(self._businesses)

    def get_business_count(self) -> int:
        """Return the number of businesses owned by the household."""
        return len(self._businesses)

    def __repr__(self) -> str:
        return (
            f"Household(household_id={self._household_id!r}, "
            f"business_count={self.get_business_count()})"
        )
