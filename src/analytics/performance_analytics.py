from src.assessments.assessment_strategy import AssessmentStrategy


class PerformanceAnalyticsEngine:
    """
    Coordinates different enterprise performance assessments.

    Assessment strategies can be registered and executed
    through a common interface.
    """

    def __init__(self):
        self._strategies: list[AssessmentStrategy] = []

    @property
    def strategies(self) -> tuple:
        return tuple(self._strategies)

    def register_strategy(self, strategy: AssessmentStrategy) -> None:
        if not isinstance(strategy, AssessmentStrategy):
            raise TypeError(
                "Strategy must inherit from AssessmentStrategy."
            )

        if strategy in self._strategies:
            raise ValueError("Assessment strategy already registered.")

        self._strategies.append(strategy)

    def run_assessments(self, assessment) -> dict:
        results = {}

        for strategy in self._strategies:
            strategy_name = strategy.__class__.__name__
            results[strategy_name] = strategy.assess(assessment)

        return results