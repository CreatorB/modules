---
title: Modelling and Simulation
grade: 11
semester: 3
number: 5
status: deepening
strand: Computational Thinking
prerequisite: 'This book, Grade 10: Deepening, Statistics and Data Structures (queues).'
theory: 'In class: 5'' opening · 25'' lesson · 10'' quick quiz. Self-study: ± 60'' reading the examples + self-study exercises'
practicum: 'In class: practicum sheet (Question Bank). Self-study: do Levels 1–2 of the practicum sheet if given by the teacher'
---

## Chapter Goals

After this chapter, you can:

1. Explain a model as a simplification of reality.
2. Define a model's variables, rules, and assumptions.
3. Build a queue simulation in Python.
4. Test "what if" scenarios.
5. Validate a model with real data.

::: note In the workplace
Simulation is used to design airports, hospitals, traffic, factories, and even finance. With simulation, decisions are tested on a computer before spending money in the real world.
:::

## 1. What Is a Model?

A model is a **simplification** of reality to answer one question. A map is a model of a city. A queue formula is a model of a wudu area. Models always have **assumptions**, e.g. that every santri takes exactly 2 minutes for wudu.

::: table 22% -
| Element | Wudu queue example |
|---|---|
| Question | How many taps so everyone finishes before the iqamah? |
| Variables | Number of santri, number of taps, wudu duration, arrival gap |
| Rules | Santri use whichever tap frees up first |
| Assumptions | Equal wudu duration, no queue-jumping |
:::

## 2. A Simple Simulation

```
import math
def all_arrive_together(n, k, duration):
    finish = math.ceil(n / k) * duration
    wait = sum((i // k) * duration for i in range(n)) / n
    return finish, wait

def arrive_gradually(n, k, duration, gap):
    free = [0.0] * k            # when each tap becomes free
    waits = []
    for i in range(n):
        arrive = i * gap
        j = free.index(min(free))
        start = max(arrive, free[j])
        waits.append(start - arrive)
        free[j] = start + duration
    return max(free), sum(waits) / n

print(all_arrive_together(40, 6, 2))     # (14, ...)
```

## 3. "What If" Scenarios

- What if 2 more taps are added?
- What if santri arrive gradually rather than all at once?
- What if wudu takes a random 1.5–3 minutes? (use `random` with `random.seed()` so it can be repeated)

## 4. Validation

Compare the model's results with real observation: record actual queue times. If they differ a lot, fix the assumptions. A model not yet validated must not be the only basis for a decision.

## Manual Way vs AI Way

::: split
::: note Manual way (must be mastered)
Decide the model's variables and assumptions yourself from direct observation on site.
:::
+++
::: note AI way
Example prompt:<br>*"I am modelling the wudu queue with the assumptions \[assumptions\]. Which assumption is most likely not to match reality, and how can I test it?"*
:::
:::

**Check before using an AI answer:**

1. Test the simulation code with small cases you can calculate by hand.
2. Validate with observation data.
3. State the assumptions in the report.

## Adab: Reflecting on Creation and Not Thinking It Purposeless

::: adab Reflecting on Creation and Not Thinking It Purposeless
::: verse Qur'an, Ali 'Imran: 191
وَيَتَفَكَّرُونَ فِي خَلْقِ السَّمَاوَاتِ وَالْأَرْضِ رَبَّنَا مَا خَلَقْتَ هَٰذَا بَاطِلًا سُبْحَانَكَ فَقِنَا عَذَابَ النَّارِ
+++
…and they reflect on the creation of the heavens and the earth (saying), "Our Lord, You did not create this aimlessly; exalted are You; protect us from the punishment of the Fire."
:::

Modelling nature and life is part of tafakkur. The more we try to model something, the more we feel how intricate and ordered Allah's creation is, and how simple human models are.
:::

## Summary

- Model = a simplification for one question, with assumptions.
- Elements: question, variables, rules, assumptions.
- Queue simulation: the tap that frees up first.
- What-if scenarios; random with a seed.
- Validate with real data.

## Self-Study Exercises

1. 40 santri arrive together, 5 taps, 2 minutes. When does everyone finish?
2. What is a model assumption?
3. Why use random.seed?
4. The step after building a model?

::: answers
**Self-study answer key** (check after you finish): **1.** 16 minutes · **2.** A simplifying presumption, e.g. wudu always takes the same time. · **3.** So random results can be repeated exactly. · **4.** Validation with real data.
:::
