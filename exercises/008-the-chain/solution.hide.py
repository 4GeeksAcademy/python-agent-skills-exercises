START = ["transcript.md", "audio.mp3"]

CHAIN = [
    {
        "skill": "write-notes",
        "receives": ["transcript.md"],
        "leaves": ["notes.md"],
        "asks_person": False,
    },
    {
        "skill": "translate-notes",
        "receives": ["notes.md"],
        "leaves": ["notes.ca.md", "notes.en.md"],
        "asks_person": False,
    },
    {
        "skill": "write-newsletter",
        "receives": ["notes.md"],
        "leaves": ["newsletter.md"],
        "asks_person": False,
    },
    {
        "skill": "publish-episode",
        "receives": ["audio.mp3", "notes.md", "notes.ca.md", "notes.en.md", "newsletter.md"],
        "leaves": ["published.md"],
        "asks_person": True,
    },
]

IF_IT_FAILS = (
    "The chain stops before publish-episode and tells the person which translation is missing. "
    "The notes are already saved, so only translate-notes has to run again."
)


def check_chain(start, chain):
    files = set(start)
    problems = []
    for step in chain:
        for file in step["receives"]:
            if file not in files:
                problems.append((step["skill"], file))
        files.update(step["leaves"])
    return problems


problems = check_chain(START, CHAIN)
if problems:
    for skill, file in problems:
        print(f"{skill} needs {file}")
elif problems == []:
    print("The chain works")
