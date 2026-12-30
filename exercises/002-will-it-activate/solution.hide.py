REQUESTS = {
    1: "Here is the transcript of episode 12. Write the text for the website.",
    2: "Think of five topics for the next episodes.",
    3: "We need the summary and the links of yesterday's recording for the listeners.",
    4: "Invite Nora Vidal to episode 15.",
    5: "Can you list what we talked about in episode 9, and in which minute?",
}

# Write True or False
SHOULD_ACTIVATE = {1: True, 2: False, 3: True, 4: False, 5: True}

DESCRIPTION = (
    "Writes the notes of a recorded episode from its transcript: a summary, the topics with their minute and the links. "
    "Use it when somebody asks for the text for the website, the summary or the topics of an episode. "
    "Don't use it to plan new episodes or to write to guests."
)

activated = [number for number, answer in SHOULD_ACTIVATE.items() if answer]
print(f"{len(REQUESTS)} requests, {len(activated)} should activate the skill")
print(f"Your description has {len(DESCRIPTION.split())} words")
