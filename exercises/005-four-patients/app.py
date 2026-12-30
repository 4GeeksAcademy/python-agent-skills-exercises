from pathlib import Path

HERE = Path(__file__).parent
NAMES = ["sponsor-report", "guest-email", "date-format", "publish-episode"]

# "description", "inputs", "rule" or "many goals"
DEFECT = {"sponsor-report": "", "guest-email": "", "date-format": "", "publish-episode": ""}

# The number of one line that proves the defect
PROOF = {"sponsor-report": 0, "guest-email": 0, "date-format": 0, "publish-episode": 0}

# A list with "goal", "inputs", "output", "acceptance" or "errors", or the text "not a skill"
FAILS = {"sponsor-report": None, "guest-email": None, "date-format": None, "publish-episode": None}


for name in NAMES:
    print(f"\n===== {name}")
    lines = (HERE / f"{name}.md").read_text(encoding="utf-8").splitlines()
    for number, line in enumerate(lines, start=1):
        print(f"{number:>2} | {line}")

print("\n===== Your diagnosis")
for name in NAMES:
    print(f"{name}: {DEFECT[name]} | line {PROOF[name]} | {FAILS[name]}")
