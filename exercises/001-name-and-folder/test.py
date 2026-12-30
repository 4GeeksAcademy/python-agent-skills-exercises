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


def skill(*header, body="Do the task."):
    return "\n".join(["---", *header, "---", "", body, ""])


@pytest.mark.it("check_header should return an empty list when the header is right")
def test_right():
    result = load("check_header")("episode-notes", skill("name: episode-notes", "description: Writes notes: short ones."))
    assert result == [], f"The header is right, but it returned {result!r}"


@pytest.mark.it("check_header should find each problem, in order")
@pytest.mark.parametrize(
    "folder, header, expected",
    [
        ("notes", ["description: Writes notes."], ["no name"]),
        ("notes", ["name:", "description: Writes notes."], ["no name"]),
        ("notes", ["name: episode-notes", "description: Writes notes."], ["different folder"]),
        ("Notes", ["name: Notes", "description: Writes notes."], ["invalid name"]),
        ("guest-email", ["name: guest email", "description: Writes."], ["invalid name", "different folder"]),
        ("notes", ["name: notes"], ["no description"]),
        ("notes", ["other: 1"], ["no name", "no description"]),
    ],
)
def test_problems(folder, header, expected):
    result = load("check_header")(folder, skill(*header))
    assert result == expected, f"For the folder {folder!r} and {header}, expected {expected}, but it returned {result!r}"


@pytest.mark.it("check_header should ignore what is outside the header")
def test_body():
    result = load("check_header")("notes", skill("name: notes", body="description: not here\nname: other"))
    assert result == ["no description"], f"The body isn't the header. It returned {result!r}"
