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

TITLES = {
    "inputs": ("inputs", "entradas"),
    "steps": ("steps", "pasos"),
    "output": ("output", "resultado"),
    "acceptance": ("acceptance criteria", "criterios de aceptación"),
    "errors": ("if something goes wrong", "si algo sale mal"),
}


def section(key):
    """Return the lines with text of one section."""
    for part in load("SKILL").split("\n## ")[1:]:
        title, *lines = part.splitlines()
        if title.strip().lower() in TITLES[key]:
            return [line.strip() for line in lines if line.strip()]
    pytest.fail(f"The section '## {TITLES[key][0].capitalize()}' is missing")


def points(key):
    return [line for line in section(key) if line.startswith("- ")]


def has(text, *options):
    return any(option in text.lower() for option in options)


@pytest.mark.it("The header should have the name of the skill and its description")
def test_header():
    header = load("SKILL").split("---")[1]
    assert "name: guest-email\n" in header, "The name has to be guest-email"
    description = header.partition("description:")[2]
    assert len(description.split()) >= 12 and has(description, "when", "cuando"), "The description says what it does and when to use it"


@pytest.mark.it("Inputs should have at least 4 lines, and each one should say where it comes from")
def test_inputs():
    inputs = points("inputs")
    assert len(inputs) >= 4, f"There are {len(inputs)} lines that begin with '- '"
    for line in inputs:
        assert has(line, "from", "request", "ask", "`", "petición", "pregunt", "viene", "sale de"), f"Where does this input come from? {line}"


@pytest.mark.it("Inputs should have the guest, the day, the time and the address")
@pytest.mark.parametrize(
    "words",
    [("guest", "name", "invitad", "nombre"), ("day", "date", "día", "fecha"), ("time", "hour", "hora"), ("address", "studio", "place", "where the", "dirección", "estudio", "lugar")],
    ids=["guest", "day", "time", "address"],
)
def test_needed_inputs(words):
    assert has(" ".join(points("inputs")), *words), f"The email needs it, and it isn't in the inputs: {words[0]}"


@pytest.mark.it("Steps should be a list with numbers")
def test_steps():
    numbered = [line for line in section("steps") if line.partition(".")[0].isdigit()]
    assert len(numbered) >= 3, "Write at least 3 steps: 1. ..."


@pytest.mark.it("Output should name the file that the skill leaves")
def test_output():
    assert has(" ".join(section("output")), "emails/", ".md"), "Which file does it leave?"


@pytest.mark.it("Acceptance criteria should have at least 2 lines")
def test_acceptance():
    assert len(points("acceptance")) >= 2, "Write at least 2 lines that begin with '- '"


@pytest.mark.it("If something goes wrong should ask or stop, and should say that the email isn't sent")
def test_errors():
    text = " ".join(section("errors"))
    assert has(text, "ask", "stop", "wait", "pregunt", "para y", "se para", "detén", "detien", "espera", "pide"), "If an input is missing, does it ask or stop?"
    assert has(text, "send", "sent", "envía", "envia", "enviar", "envíes", "manda"), "Say that the skill never sends the email"


@pytest.mark.it("SKILL shouldn't have the implicit inputs of the original")
def test_implicit():
    text = load("SKILL").lower()
    for phrase in ["that we said", "the usual", "que dijimos", "de siempre", "habitual"]:
        assert phrase not in text, f"'{phrase}' is still there"
