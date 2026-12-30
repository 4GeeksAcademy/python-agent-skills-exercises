SKILLS = {
    "episode-notes": "---\nname: episode-notes\ndescription: Writes the notes of an episode from its transcript.\n---\n\nRead the transcript.\n",
    "guest-email": "---\nname: Guest Email\ndescription: Writes the email that invites a guest.\n---\n\nWrite the email.\n",
    "date-format": "---\nname: date-format\ndescription:\n---\n\ndescription: this line isn't in the header\n",
}


def read_header(text):
    fields = {}
    for line in text.split("---")[1].splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def check_header(folder, text):
    fields = read_header(text)
    problems = []
    name = fields.get("name", "")
    if not name:
        problems.append("no name")
    else:
        if not all(character in "abcdefghijklmnopqrstuvwxyz0123456789-" for character in name):
            problems.append("invalid name")
        if name != folder:
            problems.append("different folder")
    if not fields.get("description"):
        problems.append("no description")
    return problems


for folder, text in SKILLS.items():
    print(f"{folder}: {check_header(folder, text)}")
