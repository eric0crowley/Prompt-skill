# Reusable Templates

> Copy, fill, and use at the start of each task (structure priority).
>
> **Intake hierarchy:** the Task Intake below is the *light* form. If the
> request is vague or high-stakes, use
> `skills/prompt-engineering/prompt-engineering-for-vibecoders/playbooks/grill-for-intent.md` instead;
> if the input is sloppy/non-expert, run `promote-the-prompt.md` first.

## 1. Task Intake
```
GOAL: <what success looks like>
DOMAIN: coding | research | content | automation
PRIORITY: accuracy | speed | structure | learning (blend ok)
CONSTRAINTS: <deadlines, tools, formats, must-nots>
SUCCESS CRITERIA: <how we'll know it's done>
ASSUMPTIONS: <what I'm assuming; correct me if wrong>
```

## 2. Research Brief
```
QUESTION: <the decision this answers>
SOURCES NEEDED: <types, e.g. official docs, primary, >=2 independent>
OUTPUT: <summary length, citation style, format>
CONFIDENCE: <what would raise/lower it>
```

## 3. Content Brief
```
AUDIENCE: <who reads it>
TONE: <register, e.g. direct / formal / friendly>
LENGTH: <words or structure>
ANGLE: <the one point to land>
MUST-INCLUDE: <key points / facts / keywords>
FORMAT: <markdown / email / doc / etc.>
```

## 4. Code Plan
```
LANGUAGE/RUNTIME: <python3 3.13 / node 20 / ...>
INPUTS: <what goes in>
OUTPUTS: <what comes out, format>
STEPS:
  1. ...
  2. ...
TESTS: <happy path + edge cases>
RUN: <exact command>
```

## 5. Prompt 4-Block (for sub-tasks / content)
> Authoritative version with fill-ins for six prompt types:
> `skills/prompt-engineering/prompt-engineering-for-vibecoders/templates/prompt-blocks.md`. The XML
> skeleton below is the quick reference only.
```
<instructions> ... </instructions>
<context> ... </context>
<task> ... </task>
<output_format> ... </output_format>
```
