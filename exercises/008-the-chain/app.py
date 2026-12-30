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
        "leaves": ["translation.md", "notes.en.md"],
        "asks_person": False,
    },
    {
        "skill": "publish-episode",
        "receives": ["audio.mp3", "notes.md", "notes.ca.md", "notes.en.md", "newsletter.md"],
        "leaves": ["published.md"],
        "asks_person": False,
    },
    {
        "skill": "write-newsletter",
        "receives": ["summary.md"],
        "leaves": ["newsletter.md"],
        "asks_person": False,
    },
]

IF_IT_FAILS = ""


def check_chain(start, chain):
    # Write your code here
    return None


problems = check_chain(START, CHAIN)
if problems:
    for skill, file in problems:
        print(f"{skill} needs {file}")
elif problems == []:
    print("The chain works")
