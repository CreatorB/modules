---
title: 'Statistics for Decisions: Spread and Correlation'
grade: 10
semester: 3
number: 1
status: deepening
strand: Data and Analysis
prerequisite: 'This book, Grade 10: Pivots and Data Visualisation.'
theory: 'In class: 5'' opening · 25'' lesson · 10'' quick quiz. Self-study: ± 60'' reading the examples + self-study exercises'
practicum: 'In class: practicum sheet (Question Bank). Self-study: do Levels 1–2 of the practicum sheet if given by the teacher'
---

## Chapter Goals

After this chapter, you can:

1. Calculate the mean, median, mode, range, and standard deviation.
2. Understand how outliers affect the mean.
3. Measure correlation and read its direction.
4. Explain why correlation is not causation.
5. Recognise sampling bias in data conclusions.

::: note In the workplace
Decisions in business, health, education, and government are based on data. Analysts who understand basic statistics are not easily fooled by numbers and do not mislead others.
:::

## 1. Measures of Centre and Spread

::: table 24% 46% -
| Measure | Meaning | Calc |
|---|---|---|
| Mean | Total ÷ number of items | `=AVERAGE()` |
| Median | The middle value after sorting | `=MEDIAN()` |
| Mode | The most frequent value | `=MODE()` |
| Range | Largest − smallest | `=MAX()-MIN()` |
| Standard deviation | The average distance of data from the mean | `=STDEVP()` (population) |
:::

## 2. Outliers

Pocket money of 7 santri: 50, 55, 60, 60, 65, 70, **500** (thousand). The mean is 122.9 thousand, though nearly all are below 70 thousand. The median of 60 thousand better describes most santri. When there are outliers, report the median too.

## 3. Correlation

The correlation coefficient **r** ranges from −1 to 1. Close to 1: they rise together. Close to −1: one rises as the other falls. Close to 0: no straight-line relationship. In Calc: `=CORREL(A2:A9;B2:B9)`. In Python 3.10+: `statistics.correlation(x, y)`.

## 4. Correlation Is Not Causation

::: note A classic example
Iced tea sales correlate with the number of santri with headaches. Does iced tea cause headaches? Not necessarily. Both may be caused by **hot weather** (a third variable). Proving causation needs a designed experiment, not just correlation.
:::

## 5. Sampling Bias

A canteen satisfaction survey asked only of santri who are buying at the canteen will tend to be positive. A sample must represent the whole group.

## Manual Way vs AI Way

::: split
::: note Manual way (must be mastered)
Calculate the mean, median, and correlation in Calc yourself, then interpret them in your own words.
:::
+++
::: note AI way
Example prompt:<br>*"My data shows a correlation of 0.8 between gadget hours and marks. What third variables might explain this relationship?"*
:::
:::

**Check before using an AI answer:**

1. Recheck the calculations with Calc.
2. Do not conclude causation from correlation alone.
3. Do not upload real santri data to AI.

## Adab: The Prohibition of Inferring Causes from Coincidence (Tiyarah)

::: adab The Prohibition of Inferring Causes from Coincidence (Tiyarah)
::: verse Narrated by Abu Dawud no. 3910, At-Tirmidhi no. 1614; At-Tirmidhi said: hasan sahih
الطِّيَرَةُ شِرْكٌ، الطِّيَرَةُ شِرْكٌ
+++
Tiyarah is shirk, tiyarah is shirk.
:::

Tiyarah is taking bad omens or inferring fate from coincidental events, such as the direction birds fly. Islam forbids it because it attributes causes to what is not a cause. The lesson for data analysts: do not establish causes without valid evidence, and be certain that everything happens by Allah's decree.
:::

## Summary

- Mean, median, mode, range, standard deviation.
- Outliers pull the mean. Report the median too.
- Correlation r: −1 to 1.
- Correlation ≠ causation. Watch for third variables.
- Samples must be representative.

## Self-Study Exercises

1. The median of 3, 9, 4, 7, 5?
2. Data 10, 10, 12, 50. Which represents it better, the mean or median?
3. What does r = −0.9 mean?
4. Umbrella sales and the number of wet people correlate. The third variable?

::: answers
**Self-study answer key** (check after you finish): **1.** 5 · **2.** The median (11), because 50 is an outlier. · **3.** A strong relationship in opposite directions. · **4.** Rain.
:::
