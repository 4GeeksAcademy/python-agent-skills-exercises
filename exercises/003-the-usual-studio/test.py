import importlib.util
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent


def load(name):
    """Load one name from the student's app.py."""
    spec = importlib.util.spec_from_file_location("student_app", HERE / "app.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    try:
        spec.loader.exec_module(module)
    except Exception as error:
        pytest.fail(f"app.py stops with {type(error).__name__}: {error}")
    assert hasattr(module, name), f"app.py needs something called {name}"
    return getattr(module, name)

ANSWERS = {2, 3, 5, 7}


@pytest.mark.it("IMPLICIT should have the 4 lines, and no other")
def test_lines():
    lines = set(load("IMPLICIT"))
    extra = sorted(lines - ANSWERS)
    assert not extra, f"Everything that lines {extra} need is written. Read them again"
    assert lines == ANSWERS, f"You have found {len(lines)} of 4"


@pytest.mark.it("QUESTIONS should have a question for each one of those lines")
def test_questions():
    questions = load("QUESTIONS")
    assert set(questions) == ANSWERS, "Write one question for each line of IMPLICIT"
    for number, question in questions.items():
        assert len(question.split()) >= 4, f"The question of line {number} is too short to be useful"
    assert len(set(questions.values())) == 4, "Each line needs a different question"
