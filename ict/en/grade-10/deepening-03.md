---
title: Graphs and Shortest Routes
grade: 10
semester: 3
number: 3
status: deepening
strand: Algorithms
prerequisite: 'This book, Grade 10: Deepening, Data Structures.'
theory: 'In class: 5'' opening · 25'' lesson · 10'' quick quiz. Self-study: ± 60'' reading the examples + self-study exercises'
practicum: 'In class: practicum sheet (Question Bank). Self-study: do Levels 1–2 of the practicum sheet if given by the teacher'
---

## Chapter Goals

After this chapter, you can:

1. Know nodes, edges, weights, and direction in graphs.
2. Represent a graph with a dictionary in Python.
3. Find the shortest route with a table (Dijkstra's method) by hand.
4. Write a shortest-route program.
5. Recognise uses of graphs in maps, networks, and logistics.

::: note In the workplace
Map apps, internet networks, deliveries, and friend recommendations all use graphs. The shortest-route algorithm is one of the most widely used algorithms in the world.
:::

## 1. Graph Terms

::: table 24% -
| Term | Example at the pesantren |
|---|---|
| Node | Dormitory, Mosque, Classroom, Kitchen, Lab |
| Edge | A path between two places |
| Weight | Travel time in minutes |
| Directed | A one-way path (if any) |
:::

## 2. Storing a Graph in Python

```
graph = {
  "Dormitory": {"Mosque": 4, "Kitchen": 2},
  "Mosque":    {"Dormitory": 4, "Classroom": 3},
  "Kitchen":   {"Dormitory": 2, "Classroom": 6},
  "Classroom": {"Mosque": 3, "Kitchen": 6, "Lab": 2},
  "Lab":       {"Classroom": 2},
}
```

## 3. Dijkstra's Method with a Table

1. Give the start a distance of 0 and every other node ∞.
2. Choose the unvisited node with the smallest distance.
3. Update its neighbours' distances if going through this node is shorter.
4. Mark that node done. Repeat until the destination is done.
5. Trace back to get the route.

```
import heapq
def shortest(graph, start, goal):
    queue = [(0, start, [start])]
    done = set()
    while queue:
        dist, u, route = heapq.heappop(queue)
        if u == goal: return dist, route
        if u in done: continue
        done.add(u)
        for v, w in graph[u].items():
            if v not in done:
                heapq.heappush(queue, (dist + w, v, route + [v]))

print(shortest(graph, "Dormitory", "Lab"))   # (9, ['Dormitory', 'Mosque', 'Classroom', 'Lab'])
```

::: small
Weights must be positive for Dijkstra's method to be correct.
:::

## Manual Way vs AI Way

::: split
::: note Manual way (must be mastered)
Fill in the Dijkstra table by hand first so you understand the flow.
:::
+++
::: note AI way
Example prompt:<br>*"Check my Dijkstra step table for this graph: \[graph\] \[table\]. Point out only the first wrong step."*
:::
:::

**Check before using an AI answer:**

1. Compare the result with the program.
2. Recheck the weights you copied.
3. Understand why the route is the shortest.

## Adab: Signposts from Allah

::: adab Signposts from Allah
::: verse Qur'an, An-Nahl: 16
وَعَلَامَاتٍ ۚ وَبِالنَّجْمِ هُمْ يَهْتَدُونَ
+++
And landmarks. And by the stars they are guided.
:::

Allah made natural signs as guides for people's way. Modern navigation tools continue the use of that blessing. Be grateful and use them for good.
:::

## Summary

- Graph: nodes, edges, weights, direction.
- Store it as a nested dictionary.
- Dijkstra: choose the smallest distance, update neighbours, repeat.
- Weights must be positive.
- Used in maps, networks, logistics.

## Self-Study Exercises

1. A–B 2, B–C 3, A–C 6. The shortest route from A to C?
2. What does a weight mean on a map graph?
3. Why does Dijkstra choose the nearest node first?
4. The Python structure for storing a graph?

::: answers
**Self-study answer key** (check after you finish): **1.** A–B–C = 5 · **2.** Distance or travel time. · **3.** Because its distance is certainly final (positive weights). · **4.** A nested dictionary (adjacency list).
:::
