# Contributing

1. Open the chapter on the website and choose **Edit this page**, or edit the file in `ict/id/` or `ict/en/`.
2. Send a pull request. Checks run automatically and name the file and the problem if something is wrong.

You may update only one language. Mention it in the pull request so the other edition can follow.

By contributing you agree to license content under CC BY-SA 4.0 and code under MIT.

## Content rules

- A skill is practised manually first, then with AI, and the results are compared.
- Every chapter keeps its required headings: `## Target Bab`, `## Adab: ...`, `## Ringkasan` in Indonesian, or `## Chapter Goals`, `## Adab: ...`, `## Summary` in English.
- Religious evidence needs the Arabic text, a translation, and a reference. An ustadz reviews it before it is published.
- Lessons fit 40 minutes and should work offline on Windows where possible.
- Never add real student data, quizzes, or answer keys.

## Adding a chapter

Save it in `grade-NN/` as `s1-ch-01.md` (semester and chapter number) or `deepening-01.md`, using the same name in both languages when you add both. Start with this metadata:

```yaml
---
title: "Chapter title"
grade: 7
semester: 1
number: 1
status: core
strand: Computer Basics
---
```

- `semester`: `1`, `2`, or `3` for Deepening.
- `status`: `core`, `enrichment`, or `deepening`.
- Optional: `combine_with`, `prerequisite`, `theory`, `practicum`.

Search metadata (page title, description, canonical link, language links, and `sitemap.xml`) is generated from the
chapter title and its learning goals, so keep both specific.

## Adding an image

Save a PNG, JPG, or WebP file in `ict/images/`, then write `![Inside a computer case](images/lab-cpu.png)`. Only add images you made or are allowed to share.

## Blocks

Besides normal Markdown, these blocks open with `::: name` and close with `:::`.

| Block | Purpose |
|---|---|
| `::: note Title` | Information box |
| `::: warning Title` | Warning box |
| `::: adab Title` | Adab box |
| `::: verse Reference` | Arabic text, a `+++` line, then the translation |
| `::: split` | Two columns separated by a `+++` line |
| `::: columns 50% 50%` | Table whose cells hold lists; each column starts with `+++ Title` |
| `::: table 40% -` | Markdown table with column widths, `-` for automatic |
| `::: steps` | Flow diagram, one `- ` line per step |
| `::: figure` | Placeholder for a missing image |
| `::: small` | Small note |
| `::: answers` | Answers to self-study exercises |

Pull requests are always read by a maintainer. The automatic checks only catch common mistakes.
