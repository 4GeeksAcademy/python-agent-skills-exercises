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

GROUPS = {
    "write-notes": {1, 4, 7},
    "translate-notes": {2, 9},
    "write-newsletter": {6, 11, 12},
    "publish-episode": {3, 8},
    "rules": {5, 10},
}


@pytest.mark.it("PARTS should have each sentence in one single place")
def test_once():
    placed = [number for numbers in load("PARTS").values() for number in numbers]
    repeated = sorted({number for number in placed if placed.count(number) > 1})
    assert not repeated, f"These sentences are in more than one place: {repeated}"
    missing = sorted(set(range(1, 13)) - set(placed))
    assert not missing, f"These sentences don't have a place: {missing}"


@pytest.mark.it("Each part should only have the sentences of its goal")
@pytest.mark.parametrize("part", list(GROUPS))
def test_groups(part):
    numbers = set(load("PARTS")[part])
    extra = sorted(numbers - GROUPS[part])
    assert not extra, f"Sentences {extra} don't belong to {part}"
    assert numbers == GROUPS[part], f"{part} needs some other sentence"


@pytest.mark.it("REPEAT should only have what has to be done again")
def test_repeat():
    assert load("REPEAT") == ["translate-notes"], "Which files change if only the translation is wrong?"
