# Egypt Cities Route Finder

A Python project for our AI course. It finds a route from Cairo to another city and shows the search steps, the path and the total distance on a map.

## Cities

Alexandria, Tanta, Shebin El Kom, Mansoura, Zagazig and Damietta.

## Algorithms

BFS, DFS, DLS, UCS, Greedy Best First Search and A*.

## How to run

You need Python 3 with Tkinter.

```
python route_finder.py
```

1. Choose the goal city.
2. Choose the algorithm (for DLS, also enter the depth limit).
3. Press Search.

## Comparison

Tested on the 6 goal cities. DLS depth limit was 3.

| Algorithm | Shortest path found | Total steps |
|-----------|---------------------|-------------|
| BFS       | 5 / 6               | 33          |
| DFS       | 3 / 6               | 33          |
| DLS       | 4 / 6               | 35          |
| UCS       | 6 / 6               | 33          |
| Greedy    | 6 / 6               | 22          |
| A*        | 6 / 6               | 26          |

Greedy got the shortest path on this map, but it does not always guarantee it.
