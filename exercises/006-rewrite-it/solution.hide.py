SKILL = """---
name: guest-email
description: Writes the email that invites a guest to the podcast. Use it when somebody asks to invite a person to an episode. Don't use it to answer a guest.
---

## Inputs

- The name of the guest: from the request.
- The topic of the episode, and why this person: from the request.
- The day and the time of the recording: from the request. They're never chosen by the agent.
- The address of the studio: from `radio/contact.md`.
- The language of the email: from the request. If it doesn't say it, Spanish.

## Steps

1. Check that you have all the inputs.
2. Greet the guest and explain in two sentences why we want to talk with them.
3. Offer the day and the time, and give the address.
4. End with one question: can they come?

## Output

One file, `emails/<guest>.md`. The first line is `Subject: ...`, and then the text of the email.

## Acceptance criteria

- The text has 120 words at most.
- The day, the time and the address are the same as in the inputs.
- There is one question, and it's the last sentence.

## If something goes wrong

- If the name, the topic, the day or the time is missing, ask for it and wait. Don't write the email with an invented one.
- If the file already exists, show it and ask before you change it.
- Never send the email. A person reads it and sends it.
"""


for section in SKILL.split("\n## ")[1:]:
    title, *lines = section.splitlines()
    print(f"{title}: {len([line for line in lines if line.strip()])} lines")
