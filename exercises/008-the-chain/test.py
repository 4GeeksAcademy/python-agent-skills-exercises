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

SKILLS = {"write-notes", "translate-notes", "write-newsletter", "publish-episode"}


def step(skill, receives, leaves):
    return {"skill": skill, "receives": receives, "leaves": leaves, "asks_person": False}


@pytest.mark.it("check_chain should find the files that don't exist yet")
@pytest.mark.parametrize(
    "start, chain, expected",
    [
        (["a"], [step("one", ["a"], ["b"]), step("two", ["b"], ["c"])], []),
        (["a"], [step("two", ["b"], ["c"]), step("one", ["a"], ["b"])], [("two", "b")]),
        ([], [step("one", ["a", "b"], ["c"])], [("one", "a"), ("one", "b")]),
        (["a"], [step("one", ["a"], ["b"]), step("two", ["a", "b"], [])], []),
        ([], [step("one", ["a"], ["a"])], [("one", "a")]),
    ],
    ids=["works", "wrong order", "two missing", "uses an old file", "uses its own file"],
)
def test_check_chain(start, chain, expected):
    result = load("check_chain")(start, chain)
    assert result is not None, "check_chain has to return a list"
    assert [tuple(problem) for problem in result] == expected, f"Expected {expected}, but it returned {result!r}"


@pytest.mark.it("CHAIN should have the four skills and no missing files")
def test_chain():
    chain = load("CHAIN")
    assert len(chain) == 4 and {part["skill"] for part in chain} == SKILLS, "The chain needs the same four skills"
    files = set(load("START"))
    assert files == {"transcript.md", "audio.mp3"}, "START doesn't change"
    for part in chain:
        missing = [file for file in part["receives"] if file not in files]
        assert not missing, f"{part['skill']} receives {missing}, and nobody has left it yet"
        files.update(part["leaves"])


@pytest.mark.it("Each skill should receive what it needs")
def test_receives():
    parts = {part["skill"]: part for part in load("CHAIN")}
    assert "notes.md" in parts["write-newsletter"]["receives"], "The newsletter is written from notes.md"
    expected = {"audio.mp3", "notes.md", "notes.ca.md", "notes.en.md", "newsletter.md"}
    assert set(parts["publish-episode"]["receives"]) == expected, "What publish-episode receives was right"


@pytest.mark.it("asks_person should only be True in the skill that can't be undone")
def test_person():
    asks = {part["skill"] for part in load("CHAIN") if part["asks_person"]}
    assert asks == {"publish-episode"}, "Which skill does something that you can't undo?"


@pytest.mark.it("IF_IT_FAILS should explain what stops and what isn't lost")
def test_if_it_fails():
    assert len(load("IF_IT_FAILS").split()) >= 15, "Explain it in one or two sentences"
