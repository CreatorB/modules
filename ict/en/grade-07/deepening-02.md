---
title: 'Logic: AND, OR, NOT, and Truth Tables'
grade: 7
semester: 3
number: 2
status: deepening
strand: Computational Thinking
prerequisite: 'This book, Grade 7: Computational Thinking and Scratch.'
theory: 'In class: 5'' opening · 25'' lesson · 10'' quick quiz. Self-study: ± 60'' reading the examples + self-study exercises'
practicum: 'In class: practicum sheet (Question Bank). Self-study: do Levels 1–2 of the practicum sheet if given by the teacher'
---

## Chapter Goals

After this chapter, you can:

1. Recognise statements (propositions) that are true or false.
2. Use AND, OR, NOT correctly.
3. Build truth tables for 2–3 statements.
4. Understand if–then and De Morgan's laws.
5. Apply logic in spreadsheets, programming, and searching.

::: note In the workplace
Logic is the basic language of computers: spreadsheet formulas, program code, data filters, and system rules. People with tidy logic make fewer rule mistakes.
:::

## 1. Statements

A statement is a sentence that can be judged **True (T)** or **False (F)**. "Today is Friday" is a statement. "Please close the door" is not.

## 2. Three Basic Operators

| p | q | p AND q | p OR q | NOT p |
|---|---|---|---|---|
| T | T | T | T | F |
| T | F | F | T | F |
| F | T | F | T | T |
| F | F | F | F | T |

- **AND** is true only if **both** are true.
- **OR** is true if **at least one** is true.
- **NOT** flips the value.

## 3. A Truth Table for 3 Statements

With 3 statements there are 2 × 2 × 2 = **8 rows**. Fill in helper columns step by step, e.g. work out (p AND q) first, then OR r.

## 4. If–Then

"If it rains, then the field is wet" is **false** only when it does rain but the field is not wet. If it does not rain, the statement is not considered broken.

## 5. De Morgan's Laws

```
NOT (p AND q)  is the same as  (NOT p) OR (NOT q)
NOT (p OR q)   is the same as  (NOT p) AND (NOT q)
```

## 6. Where Logic Is Used

::: table 22% -
| Place | Example |
|---|---|
| Calc | `=AND(B2>=75; C2="paid")`, `=OR(...)`, `=NOT(...)` |
| Scratch/Python | `if mark >= 75 and attendance >= 80:` |
| Search engines | word1 word2 (AND), word1 OR word2, word1 -word2 (NOT) |
:::

## Manual Way vs AI Way

::: split
::: note Manual way (must be mastered)
Build truth tables yourself with a pencil. This is training in orderly thinking.
:::
+++
::: note AI way
Example prompt:<br>*"Check my truth table for (p AND q) OR r. Point out only the wrong rows; do not give the whole answer: \[table\]."*
:::
:::

**Check before using an AI answer:**

1. Recalculate the rows the AI points to.
2. Remember the basic rule: AND needs both to be true.
3. Compare with a Calc formula.

## Adab: Using Reason to Understand Allah's Signs

::: adab Using Reason to Understand Allah's Signs
::: verse Qur'an, Ar-Ra'd: 4 (part of the verse)
إِنَّ فِي ذَٰلِكَ لَآيَاتٍ لِّقَوْمٍ يَعْقِلُونَ
+++
Indeed, in that are signs for a people who use reason.
:::

The Qur'an repeatedly invites people to use their reason. Orderly, logical thinking is part of being grateful for the intellect, as long as it stays submissive to revelation.
:::

## Summary

- A statement is T or F.
- AND: both T. OR: at least one T. NOT: flips.
- 3 statements → 8 truth table rows.
- If–then is false only when the cause is T and the effect F.
- De Morgan: NOT (p AND q) = NOT p OR NOT q.

## Self-Study Exercises

1. p = T, q = F. What is p AND q?
2. p = T, q = F. What is p OR q?
3. How many truth table rows for 4 statements?
4. Rewrite with De Morgan: NOT (rain OR wind).

::: answers
**Self-study answer key** (check after you finish): **1.** F · **2.** T · **3.** 16 rows (2⁴) · **4.** (NOT rain) AND (NOT wind)
:::
