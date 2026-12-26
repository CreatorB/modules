---
title: 'System Architecture: Scale, Caching, and Reliability'
grade: 12
semester: 3
number: 1
status: deepening
strand: Software Engineering
prerequisite: 'This book, Grade 12: Deployment and Hosting.'
theory: 'In class: 5'' opening · 25'' lesson · 10'' quick quiz. Self-study: ± 60'' reading the examples + self-study exercises'
practicum: 'In class: practicum sheet (Question Bank). Self-study: do Levels 1–2 of the practicum sheet if given by the teacher'
---

## Chapter Goals

After this chapter, you can:

1. Explain the three-tier client–server architecture.
2. Calculate simple server load and capacity.
3. Understand vertical and horizontal scaling, and load balancers.
4. Explain caching and its effect on load.
5. Calculate availability (uptime) and recognise single points of failure.

::: note In the workplace
When an application is used by thousands, architecture decides whether it stays fast or collapses. Software architects and site reliability engineers are well-paid roles that need this way of thinking.
:::

## 1. Three Tiers

::: steps
- Presentation<br><span class="small">browser/app</span>
- Logic<br><span class="small">application server (Flask)</span>
- Data<br><span class="small">database</span>
:::

## 2. Load and Capacity

```
Load (requests/second) = concurrent active users × requests per user per second
Servers needed         = ⌈ load ÷ one server's capacity ⌉
Example: 500 users × 0.2 = 100 requests/second; capacity 40 → 3 servers
```

## 3. Scaling

::: split
::: note Vertical (scale up)
Make the server bigger: add CPU/RAM. Simple, but it has limits and remains a single point of failure.
:::
+++
::: note Horizontal (scale out)
Add servers. A load balancer shares the requests. More fault-tolerant, but more complex.
:::
:::

## 4. Caching

A cache stores frequently requested results somewhere faster (memory, CDN). With an 80% **hit** ratio, only 20% of requests reach the database.

```
Requests to the database = load × (1 − hit ratio)
```

## 5. Reliability

::: table 30% -
| Availability | Downtime per year (365 days) |
|---|---|
| 99% | ± 87.6 hours (3.65 days) |
| 99.9% | ± 8.76 hours |
| 99.99% | ± 52.6 minutes |
:::

- **Single point of failure**: a component whose failure brings the whole system down (one server, one database, one cable).
- Counter it with redundancy, database replication, and tested backups.
- Monitor and log, and prepare recovery procedures.

## Manual Way vs AI Way

::: split
::: note Manual way (must be mastered)
Draw the architecture and calculate the load with the formulas yourself before asking.
:::
+++
::: note AI way
Example prompt:<br>*"Here is the architecture of my new-santri registration app: \[description\]. Where are its single points of failure and how can they be fixed cheaply?"*
:::
:::

**Check before using an AI answer:**

1. Recalculate any capacity figures the AI gives.
2. Consider the cost and the pesantren team's skills.
3. Choose the simplest solution that is enough.

## Adab: Strengthening One Another Like a Building

::: adab Strengthening One Another Like a Building
::: verse Narrated by Al-Bukhari no. 481, Muslim no. 2585
الْمُؤْمِنُ لِلْمُؤْمِنِ كَالْبُنْيَانِ يَشُدُّ بَعْضُهُ بَعْضًا
+++
A believer to another believer is like a building whose parts strengthen one another.
:::

This hadith is about brotherhood: believers strengthen one another. As a reflection for system designers: a reliable system is built from parts that support and back each other up. Even more so its development team: helping one another and covering each other's shortcomings.
:::

## Summary

- Three tiers: presentation, logic, data.
- Load = users × requests/second. Servers = ⌈load ÷ capacity⌉.
- Vertical vs horizontal scaling (load balancer).
- Caching: to the database = load × (1 − hit).
- 99.9% availability ≈ 8.76 hours down/year. Avoid single points of failure.

## Self-Study Exercises

1. 1,000 users × 0.1 requests/second, capacity 30. How many servers?
2. Load 200, cache hit 90%. Requests to the database?
3. Downtime per year at 99%?
4. An example single point of failure?

::: answers
**Self-study answer key** (check after you finish): **1.** 4 servers (100 ÷ 30 = 3.33 → 4) · **2.** 20 per second · **3.** ± 87.6 hours · **4.** Only one database server with no backup.
:::
