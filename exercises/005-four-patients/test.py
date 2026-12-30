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

DEFECTS = {"sponsor-report": "description", "guest-email": "inputs", "date-format": "rule", "publish-episode": "many goals"}
PROOFS = {"sponsor-report": {3}, "guest-email": {9, 10}, "date-format": {3, 9}, "publish-episode": {6, 10, 11, 12, 13, 14}}
POINTS = {"goal", "inputs", "output", "acceptance", "errors"}
FAILED = {"sponsor-report": set(), "guest-email": {"inputs", "errors"}, "publish-episode": {"goal", "acceptance", "errors"}}


@pytest.mark.it("DEFECT should have the main defect of each skill")
@pytest.mark.parametrize("name", list(DEFECTS))
def test_defect(name):
    answer = load("DEFECT").get(name)
    assert answer in DEFECTS.values(), "Use one of the four defects of the table"
    assert answer == DEFECTS[name], f"{answer!r} isn't the main defect of {name}. Remember that each skill has a different one"


@pytest.mark.it("PROOF should have a line where the defect can be seen")
@pytest.mark.parametrize("name", list(PROOFS))
def test_proof(name):
    line = load("PROOF").get(name)
    assert line in PROOFS[name], f"Line {line} of {name} doesn't prove its main defect"


@pytest.mark.it("FAILS should have the points of the checklist that each skill doesn't meet")
@pytest.mark.parametrize("name", list(FAILED))
def test_fails(name):
    answer = load("FAILS").get(name)
    assert isinstance(answer, list), f"Write a list for {name}, even if it's empty"
    assert set(answer) <= POINTS, f"Use only these points: {', '.join(sorted(POINTS))}"
    extra = sorted(set(answer) - FAILED[name])
    assert not extra, f"{name} does meet {extra}. Look for the line"
    assert set(answer) == FAILED[name], f"{name} doesn't meet some other point"


@pytest.mark.it("FAILS should say which one isn't a skill")
def test_not_a_skill():
    assert load("FAILS").get("date-format") == "not a skill", "Is the format of the dates a task, or something that is always true?"
