---
title: 'Technical Writing: READMEs, Guides, and Reports'
grade: 10
semester: 3
number: 4
status: deepening
strand: Professional Communication
prerequisite: 'This book, Grade 10: Git and Grade 8: Deepening, Markdown.'
theory: 'In class: 5'' opening · 25'' lesson · 10'' quick quiz. Self-study: ± 60'' reading the examples + self-study exercises'
practicum: 'In class: practicum sheet (Question Bank). Self-study: do Levels 1–2 of the practicum sheet if given by the teacher'
---

## Chapter Goals

After this chapter, you can:

1. Write for a specific reader with a clear purpose.
2. Write a complete project README.
3. Write a step-by-step user guide.
4. Write a short technical report.
5. Apply technical style: concise, consistent, unambiguous.

::: note In the workplace
Programmers, system admins, and analysts spend much time writing documentation and reports. Clear technical writing saves the team time and prevents mistakes.
:::

## 1. Three Questions Before Writing

::: steps
- Who is the reader?<br><span class="small">beginner/expert</span>
- What is the purpose?<br><span class="small">install, use, decide</span>
- What should they be able to do after reading?
:::

## 2. README Structure

```
# Project Name
One sentence: what application and for whom.

## Features
## Installation
## Usage (with examples)
## Folder Structure
## Limitations and Plans
## Authors, Licence, and AI-Use Statement
```

## 3. User Guides

::: table 45% -
| ✘ Unclear | ✔ Clear |
|---|---|
| Then just set the settings and save. | 4. Click **Tools → Options**.<br>5. Under **Language**, choose **English**.<br>6. Click **OK**. |
:::

- One action per step, starting with an imperative verb (Click, Type, Choose).
- Write button/menu names exactly, in bold.
- Include the expected result and screenshots at important steps.
- Provide an "If something goes wrong" section.

## 4. A Short Technical Report

::: table 28% -
| Section | Content |
|---|---|
| Summary | 3 sentences: the problem, what was done, the result |
| Background | Why the work was done |
| Method | Tools, data, steps |
| Results | Numbers, tables, charts |
| Conclusions and recommendations | What it means and the next steps |
:::

## 5. Technical Style

- Short sentences. One idea per sentence.
- Consistent terms: do not switch between "folder", "directory", and "map".
- Avoid vague words: "somewhat", "several", "as soon as possible". Replace them with numbers.
- Record version changes in a changelog.

## Manual Way vs AI Way

::: split
::: note Manual way (must be mastered)
Write the draft yourself, then test it by asking a friend to follow your guide without asking questions.
:::
+++
::: note AI way
Example prompt:<br>*"Check my README: which parts would confuse a beginner? Do not rewrite it; just point them out with reasons: \[README\]."*
:::
:::

**Check before using an AI answer:**

1. Fix the indicated parts yourself.
2. Retest with a real reader.
3. Include an AI-use statement.

## Adab: A Fair Scribe Who Does Not Refuse to Write

::: adab A Fair Scribe Who Does Not Refuse to Write
::: verse Qur'an, Al-Baqarah: 282 (part of the verse)
وَلْيَكْتُب بَّيْنَكُمْ كَاتِبٌ بِالْعَدْلِ ۚ وَلَا يَأْبَ كَاتِبٌ أَن يَكْتُبَ كَمَا عَلَّمَهُ اللَّهُ
+++
…and let a scribe write it between you in justice. Let no scribe refuse to write as Allah has taught him.
:::

This verse teaches writing correctly and not refusing to write what Allah has taught. Honest, clear documentation is a trust towards its readers.
:::

## Summary

- Know the reader, the purpose, and the expected outcome.
- README: description, features, installation, usage, structure, limitations, licence.
- Guides: one action per step, exact menu names.
- Reports: summary, background, method, results, conclusions.
- Concise, consistent, no vague words.

## Self-Study Exercises

1. Fix: "Then just click the button and save."
2. The README section explaining how to run the application?
3. Why must terms be consistent?
4. The contents of a report's summary?

::: answers
**Self-study answer key** (check after you finish): **1.** E.g. "5. Click **Save**. 6. Make sure the message 'Saved' appears." · **2.** Usage · **3.** So readers do not think they are different things. · **4.** The problem, what was done, the result (± 3 sentences).
:::
