# `006` Rewrite It

`guest-email` was the patient with the implicit inputs. Yesterday it invited a biologist for "the date that we said". Nobody had said any date, so the agent chose one, on a Sunday.

This is the original:

```text
Write the email that invites the guest.

1. Greet the guest and explain why we want to talk with them.
2. Offer the date that we said.
3. Give the usual address and the time.

Output: `emails/<guest>.md`, with a subject and 120 words at most.

Acceptance criteria: the email has one date, one time, one address and one question at the end.
```

## 📝 Instructions:

Write the complete skill in `SKILL`. It has its header and these five sections, with these titles:

| Section | What it says |
| ------- | ------------ |
| `## Inputs` | At least 4 inputs, one in each line that begins with `- `. Each one says what it is and **where it comes from** |
| `## Steps` | A list with numbers: `1. ...` |
| `## Output` | Which file it leaves, and with which format |
| `## Acceptance criteria` | At least 2 lines with `- ` that somebody can check |
| `## If something goes wrong` | What it does when an input is missing. It doesn't invent it, and it doesn't send anything |

The skill **writes** the email. It never sends it.

You can also use the Spanish titles: `Entradas`, `Pasos`, `Resultado`, `Criterios de aceptación` and `Si algo sale mal`.

## 📎 Expected result:

```text
Inputs: 5 lines
Steps: 4 lines
Output: 1 lines
Acceptance criteria: 3 lines
If something goes wrong: 3 lines
```

Your numbers can be different.

## 💡 Hints:

+ An input can come from three places: the request of the person, a file with its path, or a question that the skill asks.

+ "A good email" can't be checked. "It has 120 words at most" can.

+ Does the skill say what happens if there are two dates in the request? You don't have to write everything that could happen. Choose what would do the most damage.
