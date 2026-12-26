---
title: A Simple Faraid Calculator (Basic Cases)
grade: 11
semester: 3
number: 4
status: deepening
strand: Programming
prerequisite: 'This book, Grade 11: OOP. Best taken alongside fiqh lessons on inheritance (mawarith).'
theory: 'In class: 5'' opening · 25'' lesson · 10'' quick quiz. Self-study: ± 60'' reading the examples + self-study exercises'
practicum: 'In class: practicum sheet (Question Bank). Self-study: do Levels 1–2 of the practicum sheet if given by the teacher'
---

## Chapter Goals

After this chapter, you can:

1. Understand the order of settling an estate before division.
2. Know the basic fixed shares (furud) and the children's residuary share ('asabah).
3. Translate fiqh rules into a program with fractions.
4. Check that the shares total exactly one.
5. Recognise the program's limits and the importance of verification by an ustadz.

::: note In the workplace
Translating rules (law, tax, company regulations) into correct programs is important work in technology. Faraid is excellent practice: the rules are clear, and mistakes have real consequences.
:::

::: warning Important
The science of faraid is broad and detailed. This module covers only **basic cases**: the deceased leaves at least one son, with or without a husband/wife, father, and mother. Other cases (no son, siblings, grandfather, 'awl, radd, etc.) are **not** handled. Every result must be checked by an ustadz expert in faraid.
:::

## 1. The Order Before Division

1. Reasonable funeral costs.
2. Paying off the deceased's debts.
3. Carrying out the bequest, at most one third of the estate (and not for heirs).
4. The remainder is the inheritance divided among the heirs.

## 2. Shares in Basic Cases (there is a son)

::: table 40% -
| Heir | Share |
|---|---|
| Husband | 1/4 |
| Wife (one or more, shared equally) | 1/8 |
| Mother | 1/6 |
| Father | 1/6 |
| Children | The remainder ('asabah): a son receives twice a daughter's share |
:::

## 3. A Program with Fractions

```
from fractions import Fraction as F

def divide(estate, husband=False, wife=False, father=False, mother=False, L=1, P=0):
    shares = {}
    if husband: shares["Husband"] = F(1, 4)
    if wife:    shares["Wife"]    = F(1, 8)
    if father:  shares["Father"]  = F(1, 6)
    if mother:  shares["Mother"]  = F(1, 6)
    rest = 1 - sum(shares.values())
    unit = rest / (2 * L + P)          # 1 son = 2 units, 1 daughter = 1 unit
    shares["Each son"] = 2 * unit
    if P: shares["Each daughter"] = unit
    for name, f in shares.items():
        print(f"{name:22} {str(f):>6}  Rp{round(estate * f):,}")
```

Use **Fraction** so that 1/6 does not become a rounded 0.1666…. Check: the sum of all shares (multiplied by the number of people) must be exactly 1.

## Manual Way vs AI Way

::: split
::: note Manual way (must be mastered)
Calculate the division by hand with fractions first, then match it with the program.
:::
+++
::: note AI way
Example prompt:<br>*"Check my Python inheritance division code only from a programming perspective (fractions, rounding, loops), not its legal rulings: \[code\]."*
:::
:::

**Check before using an AI answer:**

1. Legal rulings are referred to an ustadz and the kitab, not AI.
2. Test with examples from a fiqh book.
3. Do not use the program for cases outside its scope.

## Adab: The Division of Inheritance Is Allah's Decree

::: adab The Division of Inheritance Is Allah's Decree
::: verse Qur'an, An-Nisa': 11
يُوصِيكُمُ اللَّهُ فِي أَوْلَادِكُمْ ۖ لِلذَّكَرِ مِثْلُ حَظِّ الْأُنثَيَيْنِ
+++
Allah instructs you concerning your children: for the male, a share equal to that of two females.
:::

::: verse Narrated by Al-Bukhari no. 6732, Muslim no. 1615
أَلْحِقُوا الْفَرَائِضَ بِأَهْلِهَا، فَمَا بَقِيَ فَهُوَ لِأَوْلَى رَجُلٍ ذَكَرٍ
+++
Give the fixed shares to those entitled to them, and what remains goes to the nearest male relative.
:::

The division of inheritance is set directly by Allah and His Messenger. The program is only a calculating aid. Legal accuracy is referred to people of knowledge.
:::

## Summary

- Order: funeral → debts → bequest (max. 1/3) → inheritance.
- Basic cases (there is a son): husband 1/4, wife 1/8, mother 1/6, father 1/6.
- The remainder goes to the children, a son 2× a daughter.
- Use Fraction and check the total = 1.
- Basic cases only. Verification by an ustadz is required.

## Self-Study Exercises

1. The maximum limit for a bequest?
2. The wife's share when there are children?
3. Husband 1/4, mother 1/6, father 1/6. What remains for the children?
4. Remainder 1/2, children 1 son and 2 daughters. The son's share?

::: answers
**Self-study answer key** (check after you finish): **1.** One third of the estate (after debts), and not for heirs. · **2.** 1/8 · **3.** 5/12 · **4.** 1/4 (2 units of 4)
:::
