from src.analytics.business_classification import BusinessClassification
from src.analytics.business_longevity import BusinessLongevityAnalyzer


class BusinessTransitionAnalyzer:
    """
    Compares household and enterprise characteristics
    between Baseline and Graduation assessments.
    """

    VALID_PERIODS = {"Baseline", "Graduation"}

    def analyze_transitions(self, households: list) -> dict:

        household_transitions = []
        business_transitions = []

        for household in households:

            businesses = household.get_businesses()

            baseline_businesses = []
            graduation_businesses = []

            for business in businesses:

                baseline = business.get_assessment("Baseline")
                graduation = business.get_assessment("Graduation")

                if baseline is not None:
                    baseline_businesses.append(business)

                if graduation is not None:
                    graduation_businesses.append(business)

                # Determine business presence across periods.
                if baseline is not None and graduation is not None:
                    presence = "Present in both"
                elif baseline is not None:
                    presence = "Baseline only"
                elif graduation is not None:
                    presence = "Graduation only"
                else:
                    continue

                transition = {
                    "household_id": household.household_id,
                    "business_id": business.business_id,
                    "presence": presence,
                    "sector_transition": None,
                    "longevity_transition": None,
                    "surplus_change": None,
                    "performance_direction": "Not comparable"
                }

                if baseline is not None and graduation is not None:

                    # Sector transition.
                    baseline_sector = (
                        BusinessClassification.classify_business(
                            business.business_type
                        )
                    )

                    graduation_sector = (
                        BusinessClassification.classify_business(
                            business.business_type
                        )
                    )

                    transition["sector_transition"] = (
                        f"{baseline_sector} -> {graduation_sector}"
                    )

                    # Business longevity transition.
                    baseline_longevity = (
                        BusinessLongevityAnalyzer.assess_business_longevity(
                            business.start_year,
                            baseline.assessment_year
                        )["longevity_category"]
                    )

                    graduation_longevity = (
                        BusinessLongevityAnalyzer.assess_business_longevity(
                            business.start_year,
                            graduation.assessment_year
                        )["longevity_category"]
                    )

                    transition["longevity_transition"] = (
                        f"{baseline_longevity} -> {graduation_longevity}"
                    )

                    # Calculate operating surplus for both periods.
                    baseline_values = [
                        baseline.sales,
                        baseline.inventory_purchases,
                        baseline.operating_expenses
                    ]

                    graduation_values = [
                        graduation.sales,
                        graduation.inventory_purchases,
                        graduation.operating_expenses
                    ]

                    if (
                        all(value is not None for value in baseline_values)
                        and all(value is not None for value in graduation_values)
                    ):

                        baseline_surplus = (
                            baseline.sales
                            - baseline.inventory_purchases
                            - baseline.operating_expenses
                        )

                        graduation_surplus = (
                            graduation.sales
                            - graduation.inventory_purchases
                            - graduation.operating_expenses
                        )

                        change = graduation_surplus - baseline_surplus

                        transition["surplus_change"] = round(change, 2)

                        if change > 0:
                            direction = "Improved"
                        elif change < 0:
                            direction = "Declined"
                        else:
                            direction = "Unchanged"

                        transition["performance_direction"] = direction

                business_transitions.append(transition)

            # Household participation transition.
            baseline_participation = len(baseline_businesses) > 0
            graduation_participation = len(graduation_businesses) > 0

            if baseline_participation and graduation_participation:
                household_status = "Maintained participation"

            elif not baseline_participation and graduation_participation:
                household_status = "Entered participation"

            elif baseline_participation and not graduation_participation:
                household_status = "Exited participation"

            else:
                household_status = "Remained non-participating"

            household_transitions.append({
                "household_id": household.household_id,
                "baseline_participation": baseline_participation,
                "graduation_participation": graduation_participation,
                "transition": household_status
            })

        return {
            "household_transitions": household_transitions,
            "business_transitions": business_transitions,
            "household_transition_summary": self._summarize_household_transitions(
                household_transitions
            ),
            "business_presence_summary": self._summarize_business_presence(
                business_transitions
            ),
            "performance_transition_summary": self._summarize_performance(
                business_transitions
            )
        }

    @staticmethod
    def _summarize_household_transitions(transitions: list) -> dict:

        summary = {}

        for record in transitions:
            category = record["transition"]
            summary[category] = summary.get(category, 0) + 1

        return summary

    @staticmethod
    def _summarize_business_presence(transitions: list) -> dict:

        summary = {}

        for record in transitions:
            category = record["presence"]
            summary[category] = summary.get(category, 0) + 1

        return summary

    @staticmethod
    def _summarize_performance(transitions: list) -> dict:

        summary = {
            "Improved": 0,
            "Declined": 0,
            "Unchanged": 0,
            "Not comparable": 0
        }

        for record in transitions:
            category = record["performance_direction"]
            summary[category] += 1

        return summary