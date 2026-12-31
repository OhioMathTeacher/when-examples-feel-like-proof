#!/usr/bin/env python3
"""Student B's conjecture, counted. Under the rule 3n - 1 (an even number is halved, an odd n goes to 3n - 1),
compare every odd start n below N with the next even number, n + 1: which of the two has more nodes?

The nodes of a start are the distinct values its sequence visits before a value repeats. For example 15 visits
15, 44, 22, 11, 32, 16, 8, 4, 2, 1 (10 nodes) and 16 visits 16, 8, 4, 2, 1 (5 nodes).

    python3 odd_even_census.py

Prints CSV: odd starts below N, pairs, then the count and share of pairs where the odd start has more nodes,
where the two tie, and where the even start has more.
"""
MARKS = [50, 100, 200, 400, 1000, 2000, 5000, 10000, 20000, 50000, 100000, 200000, 500000, 1000000]

_nodes = {}


def step(n):
    return n // 2 if n % 2 == 0 else 3 * n - 1


def nodes(n):
    """How many distinct values the sequence from n visits. Remembers every value it has worked out."""
    path, place, x = [], {}, n
    while x not in _nodes and x not in place:
        place[x] = len(path)
        path.append(x)
        x = step(x)
    if x in _nodes:
        for back, value in enumerate(reversed(path)):
            _nodes[value] = _nodes[x] + back + 1
    else:
        first = place[x]
        length = len(path) - first
        for value in path[first:]:
            _nodes[value] = length
        for back, value in enumerate(reversed(path[:first])):
            _nodes[value] = length + back + 1
    return _nodes[n]


def main():
    assert [nodes(k) for k in (15, 16, 28, 29, 30, 128)] == [10, 5, 6, 11, 11, 8]
    print("odd_starts_below,pairs,odd_more,tie,even_more,odd_more_percent,tie_percent,even_more_percent")
    odd = tie = even = 0
    mark = 0
    for n in range(1, MARKS[-1], 2):
        a, b = nodes(n), nodes(n + 1)
        odd += a > b
        tie += a == b
        even += a < b
        while mark < len(MARKS) and n + 2 >= MARKS[mark]:
            total = odd + tie + even
            print(f"{MARKS[mark]},{total},{odd},{tie},{even},{100*odd/total:.2f},{100*tie/total:.2f},{100*even/total:.2f}")
            mark += 1


if __name__ == "__main__":
    main()
