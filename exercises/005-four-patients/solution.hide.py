from pathlib import Path

HERE = Path(__file__).parent
NAMES = ["sponsor-report", "guest-email", "date-format", "publish-episode"]

# "description", "inputs", "rule" or "many goals"
DEFECT = {
    "sponsor-report": "description",
    "guest-email": "inputs",
    "date-format": "rule",
    "publish-episode": "many goals",
}

# The number of one line that proves the defect
PROOF = {"sponsor-report": 3, "guest-email": 9, "date-format": 9, "publish-episode": 6}

# A list with "goal", "inputs", "output", "acceptance" or "errors", or the text "not a skill"
FAILS = {
    "sponsor-report": [],
    "guest-email": ["inputs", "errors"],
    "date-format": "not a skill",
    "publish-episode": ["goal", "acceptance", "errors"],
}


for name in NAMES:
    print(f"\n===== {name}")
    lines = (HERE / f"{name}.md").read_text(encoding="utf-8").splitlines()
    for number, line in enumerate(lines, start=1):
        print(f"{number:>2} | {line}")

print("\n===== Your diagnosis")
for name in NAMES:
    print(f"{name}: {DEFECT[name]} | line {PROOF[name]} | {FAILS[name]}")
