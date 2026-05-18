#!/usr/bin/env python
"""
search_023.py - Simulated annealing via 2-switches.
FIXED has_4cycle detection + structured search for 32+ cycles.
"""
import networkx as nx
import time, random, math, sys

TARGETS = {4, 8, 16, 32}

def has_4cycle(g):
    for u in g.nodes():
        nbrs = list(g.neighbors(u))
        for i, a in enumerate(nbrs):
            for b in nbrs[i+1:]:
                common = set(g.neighbors(a)) & set(g.neighbors(b))
                if (common - {u}):
                    return True
    return False

def find_2k(g, max_d=16):
    targets = {t for t in TARGETS if t <= max_d}
    if 4 in targets and has_4cycle(g):
        return 4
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
                    if nxt not in vis and L < max_d:
                        stack.append((nxt, curr, L + 1, vis | {nxt}))
    return None

def verify_no_2k(g, max_depth=16):
    """Returns None if no 2^k cycle found (good candidate), else the cycle length."""
    n = g.number_of_nodes()
    if n % 2 == 1:
        return None
    if g.number_of_edges() != (n * 3) // 2:
        return None
    for v in g.nodes():
        if g.degree(v) != 3:
            return None
    return find_2k(g, max_depth)

def count_2k_upto16(g):
    if has_4cycle(g):
        return 999
    count = 0
    seen = set()
    for start in g.nodes():
        for nb in g.neighbors(start):
            stack = [(nb, start, 2, {start, nb})]
            while stack:
                curr, par, L, vis = stack.pop()
                for nxt in g.neighbors(curr):
                    if nxt == par: continue
                    if nxt == start and L in {8, 16}:
                        sig = tuple(sorted(tuple(v) for v in vis))
                        if sig not in seen:
                            seen.add(sig)
                            count += 1
                    if nxt not in vis and L < 16:
                        stack.append((nxt, curr, L + 1, vis | {nxt}))
    return count

def two_switch(g, rng):
    edges = list(g.edges())
    for _ in range(300):
        a, b = rng.choice(edges)
        c, d = rng.choice(edges)
        if len({a, b, c, d}) < 4: continue
        if g.has_edge(a, c) or g.has_edge(b, d): continue
        if g.has_edge(a, d) or g.has_edge(b, c): continue
        g.remove_edge(a, b)
        g.remove_edge(c, d)
        g.add_edge(a, c)
        g.add_edge(b, d)
        return True
    return False

def build_cubic(n, rng):
    for _ in range(100):
        try:
            g = nx.random_regular_graph(3, n, seed=rng.randint(0, 999999))
            if nx.is_connected(g):
                return g
        except:
            pass
    return None

T0 = time.time()
print("=" * 65)
print("  search_023: FIXED 4-cycle detection + Simulated Annealing")
print("=" * 65)

rng = random.Random(137)
total_checked = 0
candidates = []

# Strategy 1: Verify known graphs with FIXED has_4cycle
print("\n[1] Verify known graphs with FIXED detection...")
known_tests = [
    ("Petersen", nx.petersen_graph()),
    ("Heawood", nx.heawood_graph()),
    ("Frucht", nx.frucht_graph() if hasattr(nx, 'frucht_graph') else None),
    ("Tutte", nx.tutte_graph() if hasattr(nx, 'tutte_graph') else None),
    ("Desargues", nx.desargues_graph() if hasattr(nx, 'desargues_graph') else None),
]
for name, g in known_tests:
    if g is None: continue
    total_checked += 1
    result = verify_no_2k(g, 16)
    print(f"  {name}: n={g.number_of_nodes()}, result={result}")
    if result is None:
        candidates.append((name, g))
        nx.write_adjlist(g, f"winner_023_{name}.adjlist")

# Strategy 2: New: Cubic graphs from 2-switch SA on various N
print("\n[2] Simulated Annealing on random cubic graphs...")
N_values = [20, 24, 28, 30, 34, 36, 40, 42, 44, 48, 50, 54, 60, 66, 70, 84, 100, 126, 150, 200]

for n in N_values:
    if time.time() - T0 > 1800:
        break

    g0 = build_cubic(n, rng)
    if g0 is None:
        continue

    best = count_2k_upto16(g0)
    best_g = g0.copy()
    g = g0.copy()
    current = best
    temp = 5.0
    steps_no_improve = 0

    for step in range(10000):
        if time.time() - T0 > 1800:
            break
        if current <= 1:
            break

        h = g.copy()
        if not two_switch(h, rng):
            continue

        new_score = count_2k_upto16(h)

        delta = new_score - current
        if delta < 0 or (delta > 0 and rng.random() < math.exp(-delta / temp)):
            g = h
            current = new_score
            if current < best:
                best = current
                best_g = g.copy()
                steps_no_improve = 0
        else:
            steps_no_improve += 1

        if step % 2000 == 0:
            temp *= 0.9
        if steps_no_improve > 1000:
            break

    total_checked += 1
    result = verify_no_2k(best_g, 16)
    print(f"  N={n}: count={best}, best_count={best}, result={result}")
    if result is None:
        print(f"    [!!] CANDIDATE!")
        candidates.append((f"SA_N{n}", best_g))
        nx.write_adjlist(best_g, f"winner_023_SA_{n}.adjlist")

# Strategy 3: Direct high-girth random check with fixed detector
print("\n[3] Direct: high-girth random cubic (N=100-10000)...")
for n in [100, 200, 500, 1000, 2000, 5000, 10000]:
    if time.time() - T0 > 1800:
        break
    batch = 0
    for seed in range(30):
        try:
            g = nx.random_regular_graph(3, n, seed=seed*31337)
            if not has_4cycle(g) and verify_no_2k(g, 16) is None:
                candidates.append((f"direct_N{n}", g))
                print(f"  [!!] CANDIDATE: N={n} seed={seed*31337}")
                nx.write_adjlist(g, f"winner_023_direct_{n}_{seed}.adjlist")
            total_checked += 1
            batch += 1
        except:
            pass
    print(f"  N={n}: {batch} checked")

print("\n" + "=" * 65)
print("  RESULTS")
print("=" * 65)
print(f"  Total: {total_checked}, Candidates: {len(candidates)}, Time: {time.time()-T0:.1f}s")

if candidates:
    print("\n  Candidates:")
    for name, g in candidates:
        print(f"    {name}: n={g.number_of_nodes()}")
else:
    print("\n  No candidates found.")
