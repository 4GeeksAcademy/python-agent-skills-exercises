# `002` Will It Activate?

This skill has perfect steps, and nobody has ever used them:

```text
name: episode-notes
description: Helps with episodes.
```

Before it opens a skill, the agent only reads its description. "Helps with episodes" doesn't say **what** it does or **when** to use it. The agent has to guess, and sometimes it opens it for the wrong task.

A good description answers both questions, with the words that a person would use when asking for it.

## 📝 Instructions:

The skill `episode-notes` reads the **transcript** of an episode that is already recorded, and writes the **notes** that listeners read on the website: a summary, the topics with their minute and the links.

1. In `SHOULD_ACTIVATE`, write `True` or `False` for each request: should this skill activate?

2. In `DESCRIPTION`, write a new description. It says what it does and when to use it, and it also says one thing for which it **isn't** used. Use between 20 and 80 words.

3. Read your description again next to each request. Would you decide the same if you only had that text?

## 📎 Expected result:

```text
5 requests, 3 should activate the skill
Your description has 43 words
```

Your number of words will be different.

## 💡 Hints:

+ "Use it when..." is a good way to begin the second sentence.

+ A request can talk about an episode and need another task. Which requests are like this? They help you to write for what it isn't used.

+ People don't say the name of the skill. They say "write the text for the website".
