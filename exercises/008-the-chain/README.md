# `008` The Chain

You have four small skills. Now they have to work one after the other. In a chain, each skill **receives** files and **leaves** files. The next one doesn't know what happened in the chat: it only knows what is in those files.

Two things break a chain:

- A skill receives a file that nobody has left yet.
- Something that can't be undone happens before a person looks at it.

## 📝 Instructions:

1. Complete `check_chain(start, chain)`. `start` is the list of files that exist at the beginning. It returns a list with a tuple `(skill, file)` for each file that a skill receives and that **doesn't exist yet** at that moment. If the chain works, the list is empty.

2. Click **Run**: `CHAIN` has problems. Fix it:
   - Change the order, or the names of the files, until there are no problems.
   - `write-newsletter` uses the original notes, `notes.md`.
   - Write `True` in `asks_person` for the skill that does something that can't be undone. The others don't need it.

3. In `IF_IT_FAILS`, explain in one or two sentences what the chain should do if `translate-notes` fails: what stops, and what isn't lost.

## 📎 Expected result:

Before you fix the chain, with your function finished:

```text
publish-episode needs notes.ca.md
publish-episode needs newsletter.md
write-newsletter needs summary.md
```

And after:

```text
The chain works
```

## 💡 Hints:

+ Keep the files that exist in a `set`. After each skill, add the ones that it leaves.

+ The files that a skill leaves can't be used by that same skill. First check what it receives, and then add.

+ What `publish-episode` receives is right. The rest of the chain has to give it to it.
