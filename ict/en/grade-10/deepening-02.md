---
title: 'Data Structures: Stack, Queue, and Tree'
grade: 10
semester: 3
number: 2
status: deepening
strand: Programming
prerequisite: 'This book, Grade 10: Python Dictionaries and Files.'
theory: 'In class: 5'' opening · 25'' lesson · 10'' quick quiz. Self-study: ± 60'' reading the examples + self-study exercises'
practicum: 'In class: practicum sheet (Question Bank). Self-study: do Levels 1–2 of the practicum sheet if given by the teacher'
---

## Chapter Goals

After this chapter, you can:

1. Explain why choosing a data structure matters.
2. Use a stack (LIFO) for undo and bracket checking.
3. Use a queue (FIFO) for queues.
4. Understand trees in folders, HTML, and family trees.
5. Choose the right data structure for a problem.

::: note In the workplace
Data structures are the foundation of all software and a required topic in programmer job interviews. Choosing the right structure makes programs fast and tidy.
:::

## 1. Stack: Last In, First Out (LIFO)

Like a stack of plates: the last one put on is the first taken off. Used for the Undo button, the browser's Back button, and bracket checking.

```
stack = []
stack.append(3)   # push
stack.append(7)
stack.pop()       # pop → 7, leaving [3]
```

```
def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    s = []
    for ch in text:
        if ch in "([{": s.append(ch)
        elif ch in pairs:
            if not s or s.pop() != pairs[ch]: return False
    return len(s) == 0

print(balanced("{[()]}"), balanced("([)]"))   # True False
```

## 2. Queue: First In, First Out (FIFO)

Like the queue for wudu or a printer's print queue.

```
from collections import deque
queue = deque(["Ali", "Budi"])
queue.append("Cahya")      # join the back of the queue
queue.popleft()            # leave from the front → "Ali"
```

## 3. Tree: A Branching Structure

```
ICT/                       <html>
├── Grade7/                 ├── <head>
│   └── poster.svg          └── <body>
└── Grade8/                     ├── <h1>
    └── data.ods                └── <p>
```

One **root** branches into **children**, ending in **leaves**. A tree's depth is the number of levels from the root to the furthest leaf.

## 4. Choosing a Data Structure

::: table 55% -
| Need | Structure |
|---|---|
| Ordered data, access by position | List |
| Look up by key (student number → name) | Dictionary |
| Undo the last step | Stack |
| Serve in order of arrival | Queue |
| Hierarchical data (folders, organisations) | Tree |
:::

## Manual Way vs AI Way

::: split
::: note Manual way (must be mastered)
Trace stack and queue operations on paper before writing code.
:::
+++
::: note AI way
Example prompt:<br>*"Explain when I should use a deque rather than an ordinary list for a queue in Python, with a short example."*
:::
:::

**Check before using an AI answer:**

1. Test the code with a small example.
2. Understand the reason, not just the code.
3. Compare with the official Python documentation.

## Adab: Knowledge Raises Rank

::: adab Knowledge Raises Rank
::: verse Qur'an, Al-Mujadilah: 11
يَرْفَعِ اللَّهُ الَّذِينَ آمَنُوا مِنكُمْ وَالَّذِينَ أُوتُوا الْعِلْمَ دَرَجَاتٍ
+++
Allah will raise those who have believed among you and those who were given knowledge by degrees.
:::

Abstract material such as data structures demands patience. This verse motivates us: faith and beneficial knowledge raise a person's rank with Allah.
:::

## Summary

- Stack (LIFO): append/pop. Undo, Back, brackets.
- Queue (FIFO): deque, append/popleft. Queues.
- Tree: root, children, leaves, depth.
- Choose: list, dict, stack, queue, tree as needed.

## Self-Study Exercises

1. Stack: push 1, push 2, pop, push 3. Final contents?
2. Queue: A, B, C join, then one leaves. Who leaves?
3. Is "(\]" balanced?
4. The structure suited to an Undo history?

::: answers
**Self-study answer key** (check after you finish): **1.** \[1, 3\] · **2.** A · **3.** No · **4.** Stack
:::
