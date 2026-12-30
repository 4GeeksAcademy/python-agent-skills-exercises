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

EXPECTED = {
    1: ("rule", "It's true in all the texts, not in one task"),
    2: ("skill", "It has steps, and the agent has to recognize the moment"),
    3: ("subagent", "It has to read a lot, and you only need the conclusion"),
    4: ("command", "Who decides that it begins?"),
    5: ("rule", "When does it stop being true?"),
    6: ("skill", "It has steps, and the agent has to recognize the moment"),
    7: ("rule", "Is there any task in which it can do it?"),
    8: ("command", "Who decides that it begins?"),
    9: ("subagent", "How much does it have to read, and what do you need from it?"),
    10: ("skill", "It has steps, and the agent has to recognize the moment"),
}


@pytest.mark.it("ANSWERS should have the right tool for each situation")
@pytest.mark.parametrize("number", list(EXPECTED))
def test_answers(number):
    expected, clue = EXPECTED[number]
    answer = load("ANSWERS").get(number, "")
    assert answer in ("rule", "command", "skill", "subagent"), f"Choose one of the four tools for situation {number}"
    assert answer == expected, f"Situation {number} isn't a {answer}. {clue}"


@pytest.mark.it("REASON should be a complete sentence")
def test_reason():
    assert len(load("REASON").split()) >= 10, "Explain why the dates aren't a skill"
