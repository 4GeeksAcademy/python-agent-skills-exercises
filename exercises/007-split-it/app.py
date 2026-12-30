SENTENCES = {
    1: "Correct the names of people and places in the transcript.",
    2: "Translate the notes into Catalan and English.",
    3: "Send the approved newsletter to the subscribers.",
    4: "Write a summary of 80 words at most.",
    5: "Dates are written as '14 March 2027'.",
    6: "Write three subjects for the newsletter, so a person can choose one.",
    7: "List the topics of the episode with their minute.",
    8: "Upload the audio and the approved pages to the website.",
    9: "Check that each translation has the same topics and the same minutes as the original.",
    10: "Never write the phone number of a guest.",
    11: "Write the text of the newsletter in 100 words at most, from the notes.",
    12: "Put the link of the episode in the draft of the newsletter.",
}

PARTS = {
    "write-notes": [],
    "translate-notes": [],
    "write-newsletter": [],
    "publish-episode": [],
    "rules": [],
}

REPEAT = []

for part, numbers in PARTS.items():
    print(f"{part}: {len(numbers)}")
placed = [number for numbers in PARTS.values() for number in numbers]
missing = [str(number) for number in SENTENCES if number not in placed]
print(f"Sentences without a place: {', '.join(missing) or 'none'}")
