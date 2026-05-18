#!/usr/bin/env python
"""
search_022.py - Simulated annealing via 2-switches to eliminate 2^k cycles
Uses edge-rotation (2-switch) mutations to evolve cubic graphs
toward having NO 2^k cycles, while preserving the cubic property.
"""
import networkx as nx
import time, random, copy, math, sys

TARGETS = {4, 8, 16, 32}

def has_4cycle(g):
    for u in g.nodes():
        nu = set(g.neighbors(u))
        for v in g.neighbors(u):
            if u < v:
                nv = set(g.neighbors(v))
                common = nu & nv
                if len(common) > 2 or (len(common) >= 1 and not (len(common) == 1 and u in nv and v in nu)):
                    for w in common:
                        if w != u and w != v:
                            return True
    return False

def find_shortest_2k(g):
    """Find shortest 2^k cycle in g. Returns length or None."""
    if has_4cycle(g):
        return 4
    targets = {8, 16}
    for start in g.nodes():
        for nb in g.neighbors(start):
            stack = [(nb, start, 2, {start, nb})]
            while stack:
                curr, par, L, vis = stack.pop()
                for nxt in g.neighbors(curr):
                    if nxt == par:
                        continue
                    if nxt == start and L in targets:
                        return L
                    if nxt not in vis and L < 16:
                        stack.append((nxt, curr, L + 1, vis | {nxt}))
    return None

def count_2k_cycles_16(g):
    """Count total 2^k cycles of length <= 16 in g (rough, using DFS from each edge)."""
    if has_4cycle(g):
        return 999
    count = 0
    checked = set()
    for start in g.nodes():
        for nb in g.neighbors(start):
            edge_key = tuple(sorted([start, nb]))
            stack = [(nb, start, 2, {start, nb})]
            while stack:
                curr, par, L, vis = stack.pop()
                for nxt in g.neighbors(curr):
                    if nxt == par:
                        continue
                    if nxt == start and L in {8, 16}:
                        path_set = frozenset(vis)
                        if path_set not in checked:
                            checked.add(path_set)
                            count += 1
                    if nxt not in vis and L < 16:
                        stack.append((nxt, curr, L + 1, vis | {nxt}))
    return count

def two_switch(g, rng):
    """Apply a random 2-switch to cubic graph g (mutates in-place). Returns True if successful."""
    n = g.number_of_nodes()
    edges = list(g.edges())
    for _ in range(200):
        e1 = rng.choice(edges)
        e2 = rng.choice(edges)
        a, b = e1
        c, d = e2
        if len({a, b, c, d}) < 4:
            continue
        if g.has_edge(a, c) or g.has_edge(b, d):
            continue
        if g.has_edge(a, d) or g.has_edge(b, c):
            continue
        g.remove_edge(a, b)
        g.remove_edge(c, d)
        g.add_edge(a, c)
        g.add_edge(b, d)
        return True
    return False

def build_cubic_graph(n, rng):
    """Build a random connected cubic graph on n vertices."""
    for _ in range(500):
        try:
            g = nx.random_regular_graph(3, n, seed=rng.randint(0, 1000000))
            if nx.is_connected(g):
                return g
        except:
            pass
    return None

T0 = time.time()
print("=" * 65)
print("  search_022: Simulated Annealing via 2-switches")
print("  Evolving cubic graphs to eliminate 2^k cycles")
print("=" * 65)

rng = random.Random(42)
total_attempts = 0
candidates = []

# Strategy: Start from random cubic graphs, apply 2-switches
# to minimize the count of 2^k cycles. Use simulated annealing.
for n in [20, 24, 28, 30, 36, 40, 44, 48, 54, 60, 70, 84, 100, 126, 150, 200]:
    if time.time() - T0 > 1800:
        print("  Timeout after", n)
        break

    print(f"\n[N={n}] Trying to evolve away from 2^k cycles...")

    best_count = float('inf')
    best_g = None
    stagnation = 0
    temp = 10.0

    for run in range(30):
        g = build_cubic_graph(n, rng)
        if g is None:
            continue

        current_count = count_2k_cycles_16(g)
        if current_count < best_count:
            best_count = current_count
            best_g = g.copy()

        # SA loop
        for step in range(5000):
            if time.time() - T0 > 1800:
                break
            if current_count <= 1:
                break

            h = g.copy()
            if not two_switch(h, rng):
                continue

            new_count = count_2k_cycles_16(h)
            delta = new_count - current_count

            if delta < 0 or (delta > 0 and rng.random() < math.exp(-delta / temp)):
                g = h
                current_count = new_count
                if current_count < best_count:
                    best_count = current_count
                    best_g = g.copy()
                    stagnation = 0
            else:
                stagnation += 1

        if time.time() - T0 > 1800:
            break

        if step % 1000 == 0:
            temp *= 0.95

        if current_count <= 1:
            break

    if best_g is not None:
        total_attempts += 1
        result = find_shortest_2k(best_g)
        if result is None:
            print(f"  [!!] CANDIDATE: N={n} after SA! No 4/8/16-cycle!")
            candidates.append(("sa", best_g))
            nx.write_adjlist(best_g, f"winner_022_sa_{n}.adjlist")
        else:
            print(f"  Best N={n}: shortest 2^k cycle = {result} (count={best_count})")
    else:
        print(f"  N={n}: failed to build")

print("\n" + "=" * 65)
print("  RESULTS")
print("=" * 65)
print(f"  Attempts: {total_attempts}")
print(f"  Candidates: {len(candidates)}")
print(f"  Time: {time.time()-T0:.1f}s")

if candidates:
    print("\n  [!!!] CANDIDATES FOUND [!!!]")
    for typ, g in candidates:
        n = g.number_of_nodes()
        print(f"    {typ}: N={n}")
        nx.write_adjlist(g, f"WINNER_022_{typ}_{n}.adjlist")
        # Verify
        if find_shortest_2k(g) is None:
            print(f"      Verified: NO 2^k cycle up to 16")
        else:
            print(f"      WARNING: has 2^k cycle (bug?)")
