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

ANSWERS = {1: True, 2: False, 3: True, 4: False, 5: True}


def has(text, *options):
    return any(option in text.lower() for option in options)


@pytest.mark.it("SHOULD_ACTIVATE should have the right answer for each request")
@pytest.mark.parametrize("number", list(ANSWERS))
def test_requests(number):
    answer = load("SHOULD_ACTIVATE").get(number)
    assert answer in (True, False), f"Write True or False for request {number}"
    assert answer == ANSWERS[number], f"Read request {number} again: does it ask for the notes of a recorded episode?"


@pytest.mark.it("DESCRIPTION should have between 20 and 80 words")
def test_length():
    words = len(load("DESCRIPTION").split())
    assert 20 <= words <= 80, f"It has {words} words"


@pytest.mark.it("DESCRIPTION should say what the skill reads and what it writes")
def test_what():
    description = load("DESCRIPTION")
    assert has(description, "transcript", "transcripción", "transcripcion"), "It doesn't say what the skill reads"
    assert has(description, "notes", "summary", "notas", "resumen"), "It doesn't say what the skill writes"


@pytest.mark.it("DESCRIPTION should say when to use the skill, and when not to")
def test_when():
    description = load("DESCRIPTION")
    assert has(description, "when", "cuando"), "It doesn't say when to use it"
    assert has(description, "don't", "do not", "not for", "not to", "isn't", "never", "no la uses", "no se usa", "no sirve", "no es para", "nunca"), (
        "It doesn't say for what it isn't used"
    )


@pytest.mark.it("DESCRIPTION shouldn't say 'helps with'")
def test_vague():
    assert not has(load("DESCRIPTION"), "helps with", "ayuda con"), "'Helps with' can be anything. Say what it does"
