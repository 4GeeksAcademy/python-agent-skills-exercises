# `001` The Name and the Folder

Marta wrote a skill for Radio Marea, but the agent doesn't see it. There isn't any error. It simply isn't there.

A skill begins with a header between two lines of `---`:

```text
.agents/skills/episode-notes/SKILL.md

---
name: episode-notes
description: Writes the notes of an episode from its transcript. Use when...
---
```

The agent needs both fields. And the `name` has to be **the same as the folder**, with only lowercase letters, numbers and hyphens. If it isn't, some editors ignore the skill in silence.

## 📝 Instructions:

Complete `check_header(folder, text)`. It receives the name of the folder and the text of the `SKILL.md`, and returns a list with the problems, in this order:

| Problem | When |
| ------- | ---- |
| `"no name"` | There isn't any `name`, or it's empty |
| `"invalid name"` | It has something that isn't a lowercase letter, a number or a hyphen |
| `"different folder"` | It isn't the same as the folder |
| `"no description"` | There isn't any `description`, or it's empty |

If there is no name, don't check the other two problems of the name. If everything is right, it returns an empty list.

## 📎 Expected result:

```text
episode-notes: []
guest-email: ['invalid name', 'different folder']
date-format: ['no description']
```

## 💡 Hints:

+ In this exercise, each field uses one line. You don't need a library to read YAML.

+ Look only between the first two `---`. The body of a skill can also have a line that begins with `name:`.

+ `str.partition(":")` separates a line at the first colon. The description can have more.
