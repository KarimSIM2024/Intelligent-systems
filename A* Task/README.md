# A* Search Algorithm Task

**Student Name:** Karim Wael Zaghloul Balbaa  
**Student ID:** 241482823

---

## 📋 Overview

This project provides a Python implementation of the A* search algorithm, along with a step-by-step trace of its execution on a specific graph. The implementation is designed to find the optimal (lowest-cost) path from a start node to one of several possible goal nodes.

![A* Task](A*_Task.jpg)

---

## 📖 Table of Contents

- [Graph & Heuristics](#-graph--heuristics)
- [Algorithm Explanation](#-algorithm-explanation)
- [Solution Steps](#-solution-steps-finding-the-optimal-goal-g2)
- [Final Solution](#-final-solution)

---

## 🗺️ Graph & Heuristics

### Graph Structure

```
S → A (3), B (1), C (5)
A → G1 (10), E (7)
B → C (2), F (2)
C → G3 (11)
D → G2 (5)
E → G1 (2)
F → D (1)
```

**Goal Nodes:** G1, G2, G3

### Heuristic (H) Table

| Node | H-Cost |
| :--- | :--- |
| S | 8 |
| A | 9 |
| B | 1 |
| C | 3 |
| D | 4 |
| E | 1 |
| F | 5 |
| G1 | 0 |
| G2 | 0 |
| G3 | 0 |

### Cost Formula

**f-cost = g-cost + h-cost**

- **g-cost:** The actual cost of the path from the start ('S')
- **h-cost:** The heuristic (estimated) cost from the last node in the path to the goal

---

## 🔍 Algorithm Explanation

This explanation traces the `a_star_search` algorithm using the graph structure from the code. The algorithm finds the optimal path to a goal.

### Key Concepts

- **f(path) = g(path) + h(last_node)**
- The queue is sorted by the **lowest f-cost** (and alphabetically for ties)
- Paths are shown as `[Node1, Node2, ...]`
- Costs are shown as `(f-cost)`

---

## 📊 Solution Steps: Finding the Optimal Goal (G2)

The `a_star_search.py` script runs the search for each goal (G1, G2, G3) and finds the cheapest one. The trace below shows the steps to find the best one, which is **G2**.

| Current Path (f-cost) | Priority Queue (Path (f-cost)) | Visited |
| :--- | :--- | :--- |
| `-` | `[S] (8)` <small>g=0, h(S)=8, f=8</small> | `[]` |
| `[S] (8)` | `[S,B] (2)` <small>g=1, h(B)=1, f=2</small><br>`[S,C] (8)` <small>g=5, h(C)=3, f=8</small><br>`[S,A] (12)` <small>g=3, h(A)=9, f=12</small> | `[S]` |
| `[S,B] (2)` | `[S,B,C] (6)` <small>g=1+2=3, h(C)=3, f=6</small><br>`[S,C] (8)`<br>`[S,B,F] (8)` <small>g=1+2=3, h(F)=5, f=8</small><br>`[S,A] (12)` | `[S, B]` |
| `[S,B,C] (6)` | `[S,C] (8)`<br>`[S,B,F] (8)`<br>`[S,A] (12)`<br>`[S,B,C,G3] (14)` <small>g=3+11=14, h(G3)=0, f=14</small> | `[S, B, C]` |
| `[S,C] (8)` | `[S,B,F] (8)` <small>This path is tied with [S,C] but is processed next</small><br>`[S,A] (12)`<br>`[S,B,C,G3] (14)`<br><small>'C' is already visited. Path skipped.</small> | `[S, B, C]` |
| `[S,B,F] (8)` | `[S,B,F,D] (8)` <small>g=3+1=4, h(D)=4, f=8</small><br>`[S,A] (12)`<br>`[S,B,C,G3] (14)` | `[S, B, C, F]` |
| `[S,B,F,D] (8)` | `[S,B,F,D,G2] (9)` <small>g=4+5=9, h(G2)=0, f=9</small><br>`[S,A] (12)`<br>`[S,B,C,G3] (14)` | `[S, B, C, F, D]` |
| `[S,B,F,D,G2] (9)` | `-` | `[S, B, C, F, D, G2]` |

> ✅ **Goal Reached!** The node G2 is a goal. When searching for G2, the algorithm stops here.

### Comparison with Other Paths

The other paths are more expensive:

- **S → A → E → G1** (f=12)
- **S → B → C → G3** (f=14)

Therefore, **G2 is the optimal solution**.

---

## ✅ Final Solution

### Optimal Path

```
S → B → F → D → G2
```

**Path Representation:** `[S, B, C, F, D, G2]`

### Cost Calculation

- **G-cost** = (S→B) + (B→F) + (F→D) + (D→G2) = 1 + 2 + 1 + 5 = **9**
- **H-cost** (at goal) = **0**
- **F-cost** = G-cost + H-cost = 9 + 0 = **9**

---

*This task demonstrates the A* search algorithm's ability to find the optimal path by efficiently exploring the search space using both actual path costs and heuristic estimates.*
