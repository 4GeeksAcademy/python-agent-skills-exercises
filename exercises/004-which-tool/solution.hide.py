SITUATIONS = {
    1: "All the texts for the listeners use 'you', never 'the user'.",
    2: "When somebody brings a transcript, the notes are written with the same five steps.",
    3: "Read the 140 transcripts of the archive and tell me in which ones we talked about water.",
    4: "Delete the drafts of the season. Only when I write it, never on the agent's own initiative.",
    5: "Dates are written as '14 March 2027' in every file.",
    6: "When a guest says yes, prepare their sheet: a short biography, a photo and three questions.",
    7: "The agent never shows the phone number of a guest.",
    8: "At the end of the month, I write its name and it prepares the closing report. No other day.",
    9: "Compare our last 60 programmes with the ones of three other radios, without filling this chat, and give me five ideas.",
    10: "When somebody asks for subtitles, they are made with our format and checked at the end.",
}

ANSWERS = {
    1: "rule",
    2: "skill",
    3: "subagent",
    4: "command",
    5: "rule",
    6: "skill",
    7: "rule",
    8: "command",
    9: "subagent",
    10: "skill",
}

REASON = "It isn't a task with steps. It has to be true in every file, and a skill is only read when it activates."

for tool in ["rule", "command", "skill", "subagent"]:
    print(f"{tool}: {list(ANSWERS.values()).count(tool)}")
