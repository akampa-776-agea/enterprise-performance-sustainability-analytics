
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .business_assessment import BusinessAssessment


class Business:
    """
    Represents an enterprise owned by a household.

    Business identity and characteristics remain consistent
    across assessment periods.
    """

    VALID_PERIODS = {"Baseline", "Graduation"}

    def __init__(
        self,
        business_id: str,
        business_type: str,
        start_year: int,
        capital_source: str
    ):
        if not business_id or not business_id.strip():
            raise ValueError("Business ID cannot be empty.")

        if not business_type or not business_type.strip():
            raise ValueError("Business type cannot be empty.")

        if not isinstance(start_year, int) or isinstance(start_year, bool):
            raise ValueError("Start year must be an integer.")

        if start_year < 1900:
            raise ValueError("Invalid business start year.")

        if not capital_source or not capital_source.strip():
            raise ValueError("Capital source cannot be empty.")

        self._business_id = business_id.strip()
        self._business_type = business_type.strip()
        self._start_year = start_year
        self._capital_source = capital_source.strip()
        self._assessments: list[BusinessAssessment] = []

    @property
    def business_id(self) -> str:
        return self._business_id

    @property
    def business_type(self) -> str:
        return self._business_type

    @property
    def start_year(self) -> int:
        return self._start_year

    @property
    def capital_source(self) -> str:
        return self._capital_source

    @property
    def assessments(self) -> tuple:
        return tuple(self._assessments)

    def add_assessment(self, assessment: BusinessAssessment) -> None:
        """Add an assessment record to the business."""

        if assessment.assessment_period not in self.VALID_PERIODS:
            raise ValueError("Invalid assessment period.")

        if any(
            record.assessment_period == assessment.assessment_period
            for record in self._assessments
        ):
            raise ValueError(
                f"Business {self._business_id} already has a "
                f"{assessment.assessment_period} assessment."
            )

        self._assessments.append(assessment)

    def get_assessment(
        self, assessment_period: str
    ) -> BusinessAssessment | None:
        """Retrieve an assessment for a specified period."""

        for assessment in self._assessments:
            if assessment.assessment_period == assessment_period:
                return assessment

        return None

    def get_assessments(self) -> tuple:
        """Return all assessment records."""
        return tuple(self._assessments)

    def __repr__(self) -> str:
        return (
            f"Business(business_id={self._business_id!r}, "
            f"business_type={self._business_type!r}, "
            f"assessments={len(self._assessments)})"
        )
