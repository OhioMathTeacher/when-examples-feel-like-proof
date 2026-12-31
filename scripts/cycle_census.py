#!/usr/bin/env python3
"""Where every start from 1 to N ends up under a rule that halves an even number and sends an odd n to m*n + b.

The limits are the applet's (Orbit Explorer): a sequence is followed for at most 600 steps, and it is
dropped when a value passes one trillion. "Passed the limit" is what can be observed. Nobody has proved
that such a sequence never comes back, so this script never says "diverges".

    python3 cycle_census.py            # the three rules of the chapter, starts 1 to 10,000
    python3 cycle_census.py 100000     # another range

Prints one line per rule and outcome as CSV: rule, outcome, cycle (smallest member first), starts, share.
"""
import sys

MAX_STEPS = 600
MAX_VALUE = 10**12
RULES = [(3, -1), (7, 1), (3, 1)]


def outcome(start, m, b):
    """('cycle', members from the smallest) or ('passed the limit',) or ('no end in 600 steps',)."""
    seen = {start: 0}
    path = [start]
    n = start
    for _ in range(MAX_STEPS):
        n = n // 2 if n % 2 == 0 else m * n + b
        if n > MAX_VALUE:
            return ("passed the limit",)
        if n in seen:
            cycle = path[seen[n]:]
            lo = cycle.index(min(cycle))
            return ("cycle", tuple(cycle[lo:] + cycle[:lo]))
        seen[n] = len(path)
        path.append(n)
    return ("no end in 600 steps",)


def rule_name(m, b):
    return f"{m}n {'+' if b > 0 else '-'} {abs(b)}"


def main():
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000
    print("rule,outcome,cycle,starts,share_percent")
    for m, b in RULES:
        counts = {}
        for start in range(1, top + 1):
            key = outcome(start, m, b)
            counts[key] = counts.get(key, 0) + 1
        assert sum(counts.values()) == top
        for key in sorted(counts, key=lambda k: (k[0] != "cycle", k[1] if len(k) > 1 else ())):
            cycle = " ".join(map(str, key[1])) if key[0] == "cycle" else ""
            print(f"{rule_name(m, b)},{key[0]},{cycle},{counts[key]},{100 * counts[key] / top:.2f}")


if __name__ == "__main__":
    main()
