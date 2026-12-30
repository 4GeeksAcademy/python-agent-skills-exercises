# `004` Rule, Command, Skill or Subagent?

Not everything that you tell an agent has to be a skill. There are four options:

| Tool | Choose it when... |
| ---- | ----------------- |
| `rule` | It has to be true **always**, in any task |
| `command` | It's a task that begins only when **a person writes its name**. The agent never begins it alone |
| `skill` | It's a task with steps, and the agent has to recognize **when** it's needed |
| `subagent` | It's a separate job that has to read **a lot**, and you only need its conclusion |

If you put a rule inside a skill, it will only be true on the days when the skill activates. If you put a task inside a rule, the agent will read it in every chat, even when it isn't needed.

## 📝 Instructions:

1. In `ANSWERS`, write `"rule"`, `"command"`, `"skill"` or `"subagent"` for each situation of `SITUATIONS`.

2. In `REASON`, explain in one or two sentences why the number 5 isn't a skill.

## 📎 Expected result:

```text
rule: 3
command: 2
skill: 3
subagent: 2
```

## 💡 Hints:

+ First ask yourself: is it a task, or is it something that is true in all the tasks?

+ If it's a task: who decides that it begins? If it's always the person, it's a command.

+ In the tools that you use, a command can also be saved as a `SKILL.md`, with an option that doesn't let the agent begin it. What changes is who decides.
