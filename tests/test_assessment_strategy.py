import pytest

from src.assessments.assessment_strategy import AssessmentStrategy


def test_abstract_class_cannot_be_instantiated():
    with pytest.raises(TypeError):
        AssessmentStrategy()


def test_subclass_must_implement_assess():
    class IncompleteAssessment(AssessmentStrategy):
        pass

    with pytest.raises(TypeError):
        IncompleteAssessment()


def test_subclass_can_implement_assess():
    class TestAssessment(AssessmentStrategy):
        def assess(self, assessment):
            return "Assessment completed"

    strategy = TestAssessment()

    result = strategy.assess(None)

    assert result == "Assessment completed"

# python -m pytest tests/test_assessment_strategy.py -v