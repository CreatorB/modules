---
title: Automated Testing
grade: 11
semester: 3
number: 2
status: deepening
strand: Software Engineering
prerequisite: 'This book, Grade 11: OOP and Flask.'
theory: 'In class: 5'' opening · 25'' lesson · 10'' quick quiz. Self-study: ± 60'' reading the examples + self-study exercises'
practicum: 'In class: practicum sheet (Question Bank). Self-study: do Levels 1–2 of the practicum sheet if given by the teacher'
---

## Chapter Goals

After this chapter, you can:

1. Explain the benefits of automated testing.
2. Write tests with assert and the unittest module.
3. Design test cases: normal, boundary, and invalid input.
4. Apply the test → code → fix cycle (simple TDD).
5. Use tests to stop bugs from coming back (regressions).

::: note In the workplace
Software companies run thousands of automated tests every time code changes. Programmers who write tests are trusted to change important systems without breaking them.
:::

## 1. Why Automated Tests?

- Rechecking by hand is slow and easy to miss.
- Automated tests run in seconds every time code changes.
- Tests also become documentation: they show the expected behaviour.

## 2. assert and unittest

```
def grade(mark):
    if not 0 <= mark <= 100: raise ValueError("mark outside 0-100")
    if mark >= 90: return "A"
    if mark >= 80: return "B"
    if mark >= 70: return "C"
    return "D"

import unittest
class TestGrade(unittest.TestCase):
    def test_normal(self):    self.assertEqual(grade(85), "B")
    def test_boundary(self):
        self.assertEqual(grade(90), "A")
        self.assertEqual(grade(89), "B")
        self.assertEqual(grade(0), "D")
    def test_invalid(self):
        with self.assertRaises(ValueError): grade(101)

if __name__ == "__main__": unittest.main()
```

## 3. Designing Test Cases

::: table 22% -
| Type | Examples for grade() |
|---|---|
| Normal | 85 → B, 72 → C |
| Boundary | 90, 89, 80, 79, 70, 69, 0, 100 |
| Invalid/odd | −1, 101 → error |
:::

::: small
Most bugs hide at the **boundaries**: ≥ swapped with >, or 0 and 100 forgotten.
:::

## 4. The Test-First Cycle

::: steps
- Write a test<br><span class="small">failing (red)</span>
- Write just enough code
- The test passes<br><span class="small">(green)</span>
- Tidy the code
- Repeat
:::

When you find a bug, first write a test that proves the bug, then fix it. The same bug will never come back unnoticed.

## Manual Way vs AI Way

::: split
::: note Manual way (must be mastered)
Design boundary cases yourself from the specification. This needs understanding of the rules, not just code.
:::
+++
::: note AI way
Example prompt:<br>*"For a function with this specification: \[specification\], which boundary cases might my test list miss: \[list\]?"*
:::
:::

**Check before using an AI answer:**

1. Make sure extra tests from AI match the original specification.
2. Run all the tests.
3. Never change a test just to make it pass.

## Adab: Checking Repeatedly with Humility

::: adab Checking Repeatedly with Humility
::: verse Qur'an, Al-Mulk: 3–4
مَّا تَرَىٰ فِي خَلْقِ الرَّحْمَٰنِ مِن تَفَاوُتٍ ۖ فَارْجِعِ الْبَصَرَ هَلْ تَرَىٰ مِن فُطُورٍ ﴿٣﴾ ثُمَّ ارْجِعِ الْبَصَرَ كَرَّتَيْنِ يَنقَلِبْ إِلَيْكَ الْبَصَرُ خَاسِئًا وَهُوَ حَسِيرٌ
+++
You do not see in the creation of the Most Merciful any inconsistency. So return your vision: do you see any breaks? Then return your vision twice again; your vision will return to you humbled while it is fatigued.
:::

These verses affirm the perfection of Allah's creation, flawless even when examined again and again. As a reflection: human work is full of shortcomings, so we need humility and must check it repeatedly.
:::

## Summary

- Automated tests are fast, consistent, and serve as documentation.
- assert and unittest (assertEqual, assertRaises).
- Cases: normal, boundary, invalid.
- Cycle: failing test → code → pass → tidy.
- Bug found → write a test first → fix (prevent regressions).

## Self-Study Exercises

1. Name boundary cases for the rule "pass if mark ≥ 75".
2. The unittest method for checking an error?
3. What does regression mean?
4. May you change a test so that it passes?

::: answers
**Self-study answer key** (check after you finish): **1.** 74, 75 (and 0, 100) · **2.** `assertRaises` · **3.** An old bug reappearing after code is changed. · **4.** No, unless the specification has actually changed.
:::
