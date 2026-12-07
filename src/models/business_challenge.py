
class BusinessChallengeReport:
    """
    Stores business challenges reported by an enterprise owner
    during a specific assessment period.
    """

    VALID_PERIODS = {"Baseline", "Graduation"}

    CHALLENGE_CODES = {
        1: "Poor bookkeeping",
        2: "Mismanagement of funds",
        3: "Theft",
        4: "Debt burden",
        5: "Lack of information about prevailing market prices",
        6: "Competition/Price wars",
        7: "Poor health (Sickness)",
        8: "Unfavourable government policies",
        97: "Others, specify"
    }

    def __init__(
        self,
        report_id: str,
        business_id: str,
        assessment_period: str,
        challenge_codes: list[int] | None = None,
        other_description: str | None = None
    ):
        self._report_id = report_id
        self._business_id = business_id
        self._assessment_period = assessment_period
        self._challenge_codes = []
        self._other_description = other_description

        if challenge_codes:
            for code in challenge_codes:
                self.add_challenge(code)

    @property
    def report_id(self):
        return self._report_id

    @property
    def business_id(self):
        return self._business_id

    @property
    def assessment_period(self):
        return self._assessment_period

    @property
    def challenge_codes(self):
        return tuple(self._challenge_codes)

    @property
    def other_description(self):
        return self._other_description

    def add_challenge(self, code: int) -> None:
        if code not in self.CHALLENGE_CODES:
            raise ValueError(f"Invalid challenge code: {code}")

        if code not in self._challenge_codes:
            self._challenge_codes.append(code)

    def remove_challenge(self, code: int) -> None:
        if code in self._challenge_codes:
            self._challenge_codes.remove(code)

    def validate_challenges(self) -> bool:
        if self._assessment_period not in self.VALID_PERIODS:
            return False

        if 97 in self._challenge_codes:
            return bool(
                self._other_description
                and self._other_description.strip()
            )

        return True

    def get_challenges(self) -> list[str]:
        return [
            self.CHALLENGE_CODES[code]
            for code in self._challenge_codes
        ]
