SKILLS = {
    "episode-notes": "---\nname: episode-notes\ndescription: Writes the notes of an episode from its transcript.\n---\n\nRead the transcript.\n",
    "guest-email": "---\nname: Guest Email\ndescription: Writes the email that invites a guest.\n---\n\nWrite the email.\n",
    "date-format": "---\nname: date-format\ndescription:\n---\n\ndescription: this line isn't in the header\n",
}


def check_header(folder, text):
    # Write your code here
    return None


for folder, text in SKILLS.items():
    print(f"{folder}: {check_header(folder, text)}")
