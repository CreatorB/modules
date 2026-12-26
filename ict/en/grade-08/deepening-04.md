---
title: Plain Text, Markdown, and Open Formats
grade: 8
semester: 3
number: 4
status: deepening
strand: Office and Documents
prerequisite: 'This book, Grade 8: Advanced Writer.'
theory: 'In class: 5'' opening · 25'' lesson · 10'' quick quiz. Self-study: ± 60'' reading the examples + self-study exercises'
practicum: 'In class: practicum sheet (Question Bank). Self-study: do Levels 1–2 of the practicum sheet if given by the teacher'
---

## Chapter Goals

After this chapter, you can:

1. Explain why plain text and open formats last.
2. Understand UTF-8 encoding.
3. Write notes and READMEs in Markdown.
4. Distinguish open and closed formats.
5. Choose the right format for storing, sharing, and archiving.

::: note In the workplace
Programmers' notes, project documentation, and many note-taking apps use Markdown. Choosing the right format keeps documents openable decades from now.
:::

## 1. Plain Text: The Most Durable Format

Plain text files (.txt, .md, .csv, .py, .html) contain only characters, with no hidden formatting. They open in any application, on any system, and will very likely still open decades from now. Use **UTF-8** encoding so Arabic letters and symbols display correctly.

## 2. Markdown

::: table 48% -
| Write | Result |
|---|---|
| `# Title` · `## Subtitle` | Title and subtitle |
| `**bold**` · `*italic*` | **bold** · *italic* |
| `- item` | Bulleted list |
| `1. step` | Numbered list |
| `[text](https://address)` | Link |
| <code>\`code\`</code> | Inline code |
| `> quote` | Quotation |
| `\| a \| b \|` then `\|---\|---\|` | Table |
:::

```
# Python Notes, Chapter 3

## Loops
- `for` for a known number of times
- `while` for a condition

> Remember: indent with 4 spaces.
```

## 3. Open vs Closed Formats

::: table 40% -
| Need | Recommended open format |
|---|---|
| A document still being edited | ODT (or DOCX if others ask for it) |
| A final document to share/print | PDF (for long-term archiving: PDF/A) |
| Table data | CSV for raw data, ODS for formulas |
| Images | PNG for graphics, JPG for photos, SVG for vectors |
| Notes and documentation | TXT or MD (UTF-8) |
:::

::: small
Open formats have public specifications, so many applications can read them. Closed formats depend on one company. If its application disappears, the files may be hard to open.
:::

## Manual Way vs AI Way

::: split
::: note Manual way (must be mastered)
Write your own notes in Markdown so you understand its rules.
:::
+++
::: note AI way
Example prompt:<br>*"Turn the following notes into tidy Markdown with headings, lists, and a table, without changing the content: \[notes\]."*
:::
:::

**Check before using an AI answer:**

1. Make sure the content is not changed or added to.
2. Open the .md file in a text editor to check.
3. Save in UTF-8.

## Adab: Writing It Down So There Is No Doubt Later

::: adab Writing It Down So There Is No Doubt Later
::: verse Qur'an, Al-Baqarah: 282 (part of the verse)
وَلَا تَسْأَمُوا أَن تَكْتُبُوهُ صَغِيرًا أَوْ كَبِيرًا إِلَىٰ أَجَلِهِ ۚ ذَٰلِكُمْ أَقْسَطُ عِندَ اللَّهِ وَأَقْوَمُ لِلشَّهَادَةِ وَأَدْنَىٰ أَلَّا تَرْتَابُوا
+++
…and do not be weary of writing it, whether small or large, for its term. That is more just in the sight of Allah, stronger as evidence, and more likely to prevent doubt between you.
:::

This verse on recording debts teaches the value of clear, lasting records to prevent doubt. Keeping important notes in a durable format is one application of that value.
:::

## Summary

- Plain text (.txt, .md, .csv) is the most durable and opens anywhere.
- UTF-8 encoding for all languages.
- Markdown: #, \*\*, -, 1., \[\](), \`code\`, >, tables.
- Open formats have public specifications.
- Choose formats by need: ODT to edit, PDF/A to archive, CSV for data, PNG/SVG for graphics.

## Self-Study Exercises

1. Write Markdown for the bold text "important".
2. The best format for long-term archiving of final documents?
3. The recommended encoding so Arabic letters display correctly?
4. An open format for raw table data?

::: answers
**Self-study answer key** (check after you finish): **1.** `**important**` · **2.** PDF/A · **3.** UTF-8 · **4.** CSV
:::
