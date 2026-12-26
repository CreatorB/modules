---
title: Recursion and Algorithm Complexity
grade: 11
semester: 3
number: 1
status: deepening
strand: Algorithms
prerequisite: 'This book, Grade 11: Searching and Sorting.'
theory: 'In class: 5'' opening · 25'' lesson · 10'' quick quiz. Self-study: ± 60'' reading the examples + self-study exercises'
practicum: 'In class: practicum sheet (Question Bank). Self-study: do Levels 1–2 of the practicum sheet if given by the teacher'
---

## Chapter Goals

After this chapter, you can:

1. Explain recursion: the base case and the recursive case.
2. Write simple recursive functions.
3. Recognise the dangers of recursion without a base case and of wasted computation.
4. Read Big-O notation: O(1), O(log n), O(n), O(n log n), O(n²).
5. Choose algorithms by how their number of steps grows.

::: note In the workplace
Professional programmers judge algorithms by how quickly they slow down as data grows. Recursion and Big-O notation are required material in informatics degrees and job interviews.
:::

## 1. Recursion

A recursive function calls itself on a smaller version of the problem until it reaches a **base case** whose answer is known directly.

```
def factorial(n):
    if n <= 1:              # base case
        return 1
    return n * factorial(n - 1)   # recursive case

def digit_sum(n):
    if n < 10: return n
    return n % 10 + digit_sum(n // 10)

print(factorial(5), digit_sum(2026))   # 120 10
```

::: warning Without a base case
The function keeps calling itself until Python stops with a `RecursionError`. Make sure every call moves closer to the base case.
:::

## 2. Wasteful Recursion

```
def fib(n):                       # 0, 1, 1, 2, 3, 5, 8, ...
    return n if n < 2 else fib(n - 1) + fib(n - 2)
# fib(30) calls the function more than 2.6 million times because it recomputes the same things
```

The solution: store results already computed (memoization), e.g. with `@functools.lru_cache`, or rewrite it as an ordinary loop.

## 3. Big-O Notation: How Fast Does It Slow Down?

::: table 14% 16% 36% -
| Notation | Name | Example | Steps when n = 1,000,000 |
|---|---|---|---|
| O(1) | Constant | Getting data from a dictionary | 1 |
| O(log n) | Logarithmic | Binary search | ± 20 |
| O(n) | Linear | Linear search, summing a list | 1,000,000 |
| O(n log n) |  | Good sorting (Python's sort) | ± 20,000,000 |
| O(n²) | Quadratic | Bubble sort, two nested loops | 1,000,000,000,000 |
:::

On small data everything feels fast. On large data, the difference between O(n log n) and O(n²) can mean seconds versus days.

## Manual Way vs AI Way

::: split
::: note Manual way (must be mastered)
Trace the recursion call tree on paper for small n before running the program.
:::
+++
::: note AI way
Example prompt:<br>*"What is the complexity (Big-O) of this function, and which part makes it slow? Explain why: \[code\]."*
:::
:::

**Check before using an AI answer:**

1. Prove it by timing several sizes of n.
2. Understand the reason, not just the O label.
3. Check the function still gives correct results after optimising.

## Adab: Allah Does Not Burden Beyond Capacity

::: adab Allah Does Not Burden Beyond Capacity
::: verse Qur'an, Al-Baqarah: 286
لَا يُكَلِّفُ اللَّهُ نَفْسًا إِلَّا وُسْعَهَا
+++
Allah does not burden a soul beyond its capacity.
:::

This verse is about the obligations of the shariah, which always fit what a servant can bear. As a reflection: recursion teaches breaking a big problem into parts that can be solved. Work part by part earnestly, and do not despair at the size of the problem.
:::

## Summary

<ul><li>Recursion: a base case + a recursive case moving towards the base.</li><li>No base case → RecursionError.</li><li>Wasteful recursion (fib) is fixed with memoization or loops.</li><li>O(1) &lt; O(log n) &lt; O(n) &lt; O(n log n) &lt; O(n²).</li><li>Choose algorithms by how their steps grow.</li></ul>

## Self-Study Exercises

1. What is the base case of factorial?
2. The result of digit\_sum(907)?
3. The complexity of binary search?
4. Two nested loops of length n usually have complexity?

::: answers
**Self-study answer key** (check after you finish): **1.** n ≤ 1 → 1 · **2.** 16 · **3.** O(log n) · **4.** O(n²)
:::
