from abc import ABC, abstractmethod


class AssessmentStrategy(ABC):
    """
    Abstract base class for enterprise performance assessments.

    Subclasses must implement the assess() method.
    """

    @abstractmethod
    def assess(self, assessment):
        """
        Evaluate a business assessment and return a result.
        """
        pass