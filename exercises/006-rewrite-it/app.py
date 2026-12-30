SKILL = """---
name: guest-email
description: Writes the email that invites a guest to the podcast. Use it when somebody asks to invite a person to an episode. Don't use it to answer a guest.
---

## Inputs

## Steps

## Output

## Acceptance criteria

## If something goes wrong
"""


for section in SKILL.split("\n## ")[1:]:
    title, *lines = section.splitlines()
    print(f"{title}: {len([line for line in lines if line.strip()])} lines")
