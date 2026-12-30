# `007` Split It

`publish-episode` does everything. Last week the translation was wrong, and when Marta asked to repeat it, the agent repeated **everything**: also the newsletter. 3,000 people received it two times.

When a skill has many goals, you can't repeat one part, you can't check one part, and you can't stop in the middle. That's why we're going to split it into four:

| Skill | Its only goal |
| ----- | ------------- |
| `write-notes` | The notes of the episode, from its transcript |
| `translate-notes` | The same notes in other languages |
| `write-newsletter` | The draft of the newsletter |
| `publish-episode` | What is already approved goes out |

## 📝 Instructions:

1. In `PARTS`, write in which skill you put each sentence of `SENTENCES`. Use its number. Each one goes in **one single place**.

2. Two of the sentences don't belong to any skill, because they have to be true always. Put them in `"rules"`.

3. In `REPEAT`, write the names of the skills that you would run again if only the translation of the notes is wrong and nothing is published yet.

## 📎 Expected result:

```text
write-notes: 3
translate-notes: 2
write-newsletter: 3
publish-episode: 2
rules: 2
Sentences without a place: none
```

## 💡 Hints:

+ For each sentence, ask yourself which file it changes.

+ Writing the newsletter and sending it are two different things. One can be repeated as many times as you like. The other one can't be undone.

+ The newsletter is made with the original notes, not with the translations.
