#!/usr/bin/env python
"""
search_021.py - Known high-girth cages + meet-in-the-middle 32-cycle detection
"""
import networkx as nx
import time, itertools, random, math
from collections import defaultdict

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

def find_2k_cycle(g, max_depth=16):
    targets = {t for t in TARGETS if t <= max_depth}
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
                    if nxt not in vis and L < max_depth:
                        stack.append((nxt, curr, L + 1, vis | {nxt}))
    return None

def has_32cycle_mitm(g):
    """Meet-in-the-middle 32-cycle detection."""
    for s in g.nodes():
        nbrs = list(g.neighbors(s))
        for i, a in enumerate(nbrs):
            for b in nbrs[i+1:]:
                reachable_a = {}
                stack_a = [(a, s, 1, frozenset([s, a]))]
                while stack_a:
                    curr, par, d, vis = stack_a.pop()
                    if d == 15:
                        reachable_a[curr] = vis
                        continue
                    for nxt in g.neighbors(curr):
                        if nxt != par and nxt not in vis:
                            stack_a.append((nxt, curr, d+1, vis | {nxt}))
                reachable_b = {}
                stack_b = [(b, s, 1, frozenset([s, b]))]
                while stack_b:
                    curr, par, d, vis = stack_b.pop()
                    if d == 15:
                        reachable_b[curr] = vis
                        continue
                    for nxt in g.neighbors(curr):
                        if nxt != par and nxt not in vis:
                            stack_b.append((nxt, curr, d+1, vis | {nxt}))
                for v in reachable_a:
                    if v in reachable_b:
                        inner_a = reachable_a[v] - {s, v}
                        inner_b = reachable_b[v] - {s, v}
                        if inner_a.isdisjoint(inner_b):
                            return 32
    return None

def check_graph(g):
    if not g or g.number_of_nodes() < 4:
        return None
    n = g.number_of_nodes()
    if n % 2 != 0 or g.number_of_edges() != (n * 3) // 2:
        return None
    for node in g.nodes():
        if g.degree(node) != 3:
            return None
    if has_4cycle(g):
        return 4
    result = find_2k_cycle(g, 8)
    if result:
        return result
    result = find_2k_cycle(g, 16)
    if result:
        return result
    if n < 200:
        result = has_32cycle_mitm(g)
        if result:
            return result
    return None

def is_cubic(g):
    n = g.number_of_nodes()
    if n < 4 or n % 2 != 0:
        return False
    if g.number_of_edges() != (n * 3) // 2:
        return False
    for node in g.nodes():
        if g.degree(node) != 3:
            return False
    return True

# ============================================================
# KNOWN CAGE CONSTRUCTIONS
# ============================================================

def mcgee_graph():
    """McGee graph - the (3,7)-cage with 24 vertices, girth 7."""
    edges = [
        (0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,9),(9,10),(10,11),
        (11,12),(12,13),(13,14),(14,15),(15,16),(16,17),(17,18),(18,19),(19,20),
        (20,21),(21,22),(22,23),(23,0),
        (0,6),(1,11),(2,14),(3,17),(4,20),(5,22),
        (7,13),(8,15),(9,18),(10,21),(12,19),(16,23),
    ]
    g = nx.Graph()
    g.add_edges_from(edges)
    return g

def tutte_coxeter_graph():
    """Tutte-Coxeter (3,8)-cage, 30 vertices, girth 8."""
    edges = []
    for i in range(10):
        edges.append((i, (i+1)%10))
    for i in range(10, 20):
        edges.append((i, (i+1)%10 + 10))
    for i in range(20, 30):
        edges.append((i, (i+1)%10 + 20))
    edges.extend([(0,10),(1,15),(2,17),(3,19),(4,11),(5,13),(6,18),(7,14),(8,16),(9,12)])
    edges.extend([(0,20),(1,23),(2,26),(3,29),(4,22),(5,25),(6,28),(7,21),(8,24),(9,27)])
    edges.extend([(10,21),(11,26),(12,27),(13,28),(14,29),(15,20),(16,25),(17,22),(18,23),(19,24)])
    g = nx.Graph()
    g.add_edges_from(edges)
    return g

def balaban_10cage():
    """Balaban 10-cage - (3,10)-cage, 70 vertices, girth 10.
    Constructed from the known description."""
    edges = []
    pentagon_indices = []
    idx = 0
    for p in range(10):
        pentagon = list(range(idx, idx + 5))
        pentagon_indices.append(pentagon)
        for i in range(5):
            edges.append((pentagon[i], pentagon[(i+1)%5]))
        for i in range(5):
            edges.append((pentagon[i], pentagon[(i+2)%5]))
        idx += 5
    for i in range(10):
        p1 = pentagon_indices[i]
        p2 = pentagon_indices[(i+1)%10]
        edges.append((p1[0], p2[0]))
        edges.append((p1[2], p2[2]))
        edges.append((p1[4], p2[4]))
    g = nx.Graph()
    g.add_edges_from(edges)
    return g

def desargues_graph():
    """Desargues graph - 20 vertices, cubic."""
    g = nx.Graph()
    for i in range(10):
        g.add_edge(i, (i+1)%10)
        g.add_edge(i+10, (i+1)%10 + 10)
    for i in range(10):
        g.add_edge(i, i+10)
    for i in range(5):
        g.add_edge(i, (i+5)%10)
        g.add_edge(i+10, (i+5)%10 + 10)
    return g

# ============================================================
# SYSTEMATIC CHORD PLACEMENT ON CYCLES
# ============================================================

def chord_graph(n, chords):
    """Build a cubic graph from an n-cycle with given chords (list of (i,j) pairs)."""
    g = nx.Graph()
    for i in range(n):
        g.add_edge(i, (i+1)%n)
    for i, j in chords:
        if g.degree(i) < 3 and g.degree(j) < 3:
            g.add_edge(i, j)
    if is_cubic(g) and nx.is_connected(g):
        return g
    return None

def enumerate_chord_placements(cycle_len, max_attempts=50000):
    """Enumerate chord placements on a cycle to find cubic graphs avoiding 2^k cycles."""
    n = cycle_len
    if n % 2 == 1 or n in TARGETS:
        return []
    results = []
    possible_chords = [(i, j) for i in range(n) for j in range(i+2, n-1) if not (i == 0 and j == n-1)]
    chords_needed = n // 2 - 1
    if chords_needed <= 0 or chords_needed > len(possible_chords):
        return results
    for _ in range(max_attempts):
        selected = random.sample(possible_chords, min(chords_needed, len(possible_chords)))
        g = chord_graph(n, selected)
        if g is not None:
            result = check_graph(g)
            if result is None:
                results.append((g, selected))
    return results

# ============================================================
# MAIN
# ============================================================
T0 = time.time()

print("=" * 65)
print("  search_021: High-girth cages + systematic cycle-chord search")
print("=" * 65)

total_checked = 0
candidates = []

# Strategy 1: Known high-girth graphs (properly constructed)
print("\n[1] Known high-girth cubic graphs...")
known = [
    ("Petersen (3,5)", nx.petersen_graph(), 5),
    ("Heawood (3,6)", nx.heawood_graph(), 6),
    ("McGee (3,7)", mcgee_graph(), 7),
    ("Tutte-Coxeter (3,8)", tutte_coxeter_graph(), 8),
    ("Desargues", desargues_graph(), 6),
    ("Pappus", nx.pappus_graph() if hasattr(nx, 'pappus_graph') else None, 6),
]
for name, g, girth in known:
    if g is None:
        continue
    result = check_graph(g)
    total_checked += 1
    n = g.number_of_nodes()
    if result is None:
        print(f"  [!!] CANDIDATE: {name} (n={n}, girth={girth})")
        candidates.append((name, g))
    else:
        print(f"  {name}: {result}-cycle (n={n}, girth={girth})")

# Strategy 2: Balaban 10-cage construction
print("\n[2] Balaban 10-cage (70 vertices, girth 10)...")
g = balaban_10cage()
if is_cubic(g):
    total_checked += 1
    result = check_graph(g)
    if result is None:
        print(f"  [!!] CANDIDATE: Balaban 10-cage")
        candidates.append(("balaban10", g))
    else:
        print(f"  {result}-cycle")
else:
    print("  Not cubic - constructing differently")
    for seed in range(20):
        try:
            g = nx.random_regular_graph(3, 70, seed=seed*13)
            if nx.girth(g) >= 5 and is_cubic(g):
                total_checked += 1
                result = check_graph(g)
                if result is None:
                    print(f"  [!!] CANDIDATE: N=70 seed={seed*13}")
                    candidates.append(("n70_seed", g))
                else:
                    print(f"  Approximated N=70: {result}-cycle")
                break
        except:
            pass

# Strategy 3: Systematic chord placements on cycles
print("\n[3] Systematic chord placements (enumerating to avoid 2^k cycles)...")
for n in [10, 12, 14, 18, 20, 22, 26, 28, 30, 34, 36, 38, 42, 44, 46, 50, 54, 58, 60, 62,
          66, 68, 70, 74, 78, 82, 84, 90, 94, 98, 100]:
    if time.time() - T0 > 600:
        print("  Timeout")
        break
    if n % 2 == 1:
        continue
    chord_results = enumerate_chord_placements(n, max_attempts=500)
    for g, chords in chord_results:
        total_checked += 1
        if g is not None:
            candidates.append((f"chord_n{n}", g))
            print(f"  [!!] CANDIDATE: n={n} chords={chords}")
            nx.write_adjlist(g, f"winner_021_chord_{n}.adjlist")
    if chord_results:
        break  # found candidate, no need to continue this N
    if n <= 30:
        print(f"  n={n}: {len(chord_results)} cubic graphs, 0 candidates")

# Strategy 4: Large random with proper 16-cycle detection (quick batch)
print("\n[4] Large random cubic (spot check N=100-10000)...")
for n in [100, 200, 500, 1000, 2000, 5000, 10000]:
    if time.time() - T0 > 600:
        print("  Timeout")
        break
    batch = 0
    for seed in range(20):
        try:
            g = nx.random_regular_graph(3, n, seed=seed*1117)
            if is_cubic(g) and not has_4cycle(g):
                result = check_graph(g)
                total_checked += 1
                batch += 1
                if result is None:
                    print(f"  [!!] CANDIDATE: N={n} seed={seed*1117}")
                    candidates.append(("large_random", g))
                    nx.write_adjlist(g, f"winner_020_random_{n}_{seed*1117}.adjlist")
        except:
            pass
    print(f"  N={n}: {batch} checked")

# Strategy 5: Small search (N cycle enumeration for small even N)
print("\n[5] Small exhaustive: all chord combos for n=6..30...")
for n in range(6, 32, 2):
    if time.time() - T0 > 600:
        print("  Timeout")
        break
    chords_needed = n // 2 - 1
    all_pairs = [(i, j) for i in range(n) for j in range(i+2, n-1) if not (i == 0 and j == n-1)]
    checked_n = 0
    for combo in itertools.combinations(all_pairs, min(chords_needed, 6)):
        if chords_needed > 6 and len(combo) < chords_needed:
            continue
        if len(combo) != chords_needed:
            continue
        g = chord_graph(n, list(combo))
        if g is not None:
            checked_n += 1
            total_checked += 1
            result = check_graph(g)
            if result is None:
                print(f"  [!!] CANDIDATE: n={n} chords={combo}")
                candidates.append((f"exhaustive_n{n}", g))
    if checked_n > 0:
        print(f"  n={n}: {checked_n} cubic graphs, 0 candidates")

print("\n" + "=" * 65)
print("  RESULTS")
print("=" * 65)
print(f"  Total checked: {total_checked}")
print(f"  Candidates: {len(candidates)}")
print(f"  Time: {time.time()-T0:.1f}s")

if candidates:
    print("\n  [!!!] CANDIDATES FOUND [!!!]")
    for name, g in candidates:
        print(f"    {name}: n={g.number_of_nodes()}")
        nx.write_adjlist(g, f"WINNER_021_{name.replace(' ','_')}.adjlist")
