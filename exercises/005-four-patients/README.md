# `005` Four Patients

Four skills of Radio Marea arrive at your clinic. Each one has a **different main defect**:

| Defect | What it means |
| ------ | ------------- |
| `"description"` | It doesn't say when to use it, so it doesn't activate |
| `"inputs"` | It needs something that isn't declared |
| `"rule"` | It isn't a task. It has to be true always |
| `"many goals"` | It does the work of several skills |

Then you'll use the checklist, which looks at the rest: `goal`, `inputs`, `output`, `acceptance` and `errors`.

## 📝 Instructions:

1. Click **Run** to see the four skills with the number of each line, or open their `.md` files.

2. In `DEFECT`, write the main defect of each skill.

3. In `PROOF`, write the number of **one line** that proves it.

4. In `FAILS`, write a list with the points of the checklist that each skill doesn't meet: `["output", "errors"]`. If it meets the five, write `[]`. If it shouldn't be a skill, write `"not a skill"`: there is nothing to review.

## 📎 Expected result:

After the four skills, you see your diagnosis:

```text
sponsor-report: your defect | line 0 | your list
...
```

## 💡 Hints:

+ Begin with the main defect. A skill can have more than one problem, but one of them explains why it doesn't work.

+ `inputs` fails if **something** that it needs isn't declared, even if other things are.

+ `errors` asks: does it say what to do if something is missing or goes wrong?

+ One of the skills meets the five points, and it still doesn't work. Why? That's why the checklist and the description are two different things.
