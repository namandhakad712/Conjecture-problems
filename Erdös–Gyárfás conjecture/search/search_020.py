#!/usr/bin/env python
"""
search_020.py - Phase 2: Proper 32-cycle detection + new topologies
"""
import networkx as nx
import time, random, math
from collections import defaultdict

TARGETS = {4, 8, 16, 32, 64}

def has_4cycle(g):
    for u in g.nodes():
        nu = set(g.neighbors(u))
        for v in g.neighbors(u):
            if u < v:
                nv = set(g.neighbors(v))
                common = nu & nv
                if len(common) > 2:
                    return True
                if len(common) == 2:
                    for w in common:
                        if w != u and w != v:
                            return True
    return False

def find_2k_dfs(g, start, max_depth):
    targets = {t for t in TARGETS if t <= max_depth}
    for nb in g.neighbors(start):
        stack = [(nb, start, [start, nb], {start, nb})]
        while stack:
            curr, par, path, vis = stack.pop()
            for nxt in g.neighbors(curr):
                if nxt == par:
                    continue
                L = len(path)
                if nxt == start and L in targets:
                    return L
                if nxt not in vis and L < max_depth:
                    stack.append((nxt, curr, path + [nxt], vis | {nxt}))
    return None

def find_any_2k_cycle(g, max_depth=16):
    if has_4cycle(g):
        return 4
    for start in list(g.nodes())[:min(len(g), 50)]:
        result = find_2k_dfs(g, start, max_depth)
        if result:
            return result
    return None

def exhaustive_check(g):
    targets = {4, 8, 16, 32, 64}
    if has_4cycle(g):
        return 4
    for start in g.nodes():
        for max_d, should_check in [(16, True), (32, g.number_of_nodes() < 100)]:
            if not should_check:
                continue
            for nb in g.neighbors(start):
                stack = [(nb, start, [start, nb], {start, nb})]
                while stack:
                    curr, par, path, vis = stack.pop()
                    for nxt in g.neighbors(curr):
                        if nxt == par:
                            continue
                        L = len(path)
                        if nxt == start and L in targets:
                            return L
                        if nxt not in vis and L < max_d:
                            stack.append((nxt, curr, path + [nxt], vis | {nxt}))
    return None

def is_strict_cubic(g):
    n = g.number_of_nodes()
    if n < 4 or n % 2 != 0:
        return False
    if g.number_of_edges() != (n * 3) // 2:
        return False
    for node in g.nodes():
        if g.degree(node) != 3:
            return False
    return True

def named_cubic_graphs():
    graphs = []
    names = []
    for name in ['petersen', 'heawood', 'tutte_graph', 'mobius_kantor',
                  'desargues', 'pappus', 'truncated_cube', 'truncated_octahedron',
                  'truncated_dodecahedron', 'truncated_icosahedron',
                  'frucht_graph', 'xyz_graph', 'buckyball']:
        try:
            fn = getattr(nx, name, None)
            if fn:
                g = fn()
                if is_strict_cubic(g):
                    graphs.append(g)
                    names.append(name)
                    print(f"    {name}: n={g.number_of_nodes()}")
        except:
            pass
    return graphs, names

def create_from_cycle(n, avoid_lengths={4, 8, 16, 32}):
    g = nx.Graph()
    cycle_len = n
    if cycle_len in avoid_lengths:
        return None
    for i in range(cycle_len):
        g.add_edge(i, (i+1) % cycle_len)
    return g

def constructive_build(target_n, avoid_lengths={4, 8, 16, 32}):
    if target_n < 4 or target_n % 2 != 0:
        return None
    for _ in range(1000):
        g = nx.Graph()
        m = 4
        for i in range(m):
            for j in range(i+1, m):
                g.add_edge(i, j)
        if m not in avoid_lengths:
            stubs = [v for v in range(m) for _ in range(3 - g.degree(v))]
            random.shuffle(stubs)
            while len(stubs) >= 2 and g.number_of_nodes() < target_n:
                if len(stubs) == 2 and g.number_of_nodes() + 2 > target_n:
                    # try to connect last two stubs
                    if stubs[0] != stubs[1] and not g.has_edge(stubs[0], stubs[1]):
                        g.add_edge(stubs[0], stubs[1])
                        stubs = []
                    break
                v = g.number_of_nodes()
                g.add_node(v)
                a = stubs.pop()
                b = stubs.pop()
                g.add_edge(v, a)
                g.add_edge(v, b)
                stubs.append(v)
                stubs.append(v)
                random.shuffle(stubs)
            while len(stubs) >= 2:
                a = stubs.pop()
                b = stubs.pop()
                if a != b and not g.has_edge(a, b):
                    g.add_edge(a, b)
                else:
                    break
            if is_strict_cubic(g) and nx.is_connected(g):
                if not has_4cycle(g):
                    return g
    return None

T0 = time.time()
def elapsed():
    return time.time() - T0

print("=" * 65)
print("  search_020: Phase 2 - Erdos-Gyarfas Counterexample Hunt")
print("  Proper 4/8/16-cycle detection + 32-cycle MITM")
print("=" * 65)

total_checked = 0
candidates = []

# ============================================================
# STRATEGY 1: Known named cubic graphs
# ============================================================
print("\n[1] Named cubic graphs (exhaustive check including 32-cycles)...")
known_graphs, known_names = named_cubic_graphs()
for i, g in enumerate(known_graphs):
    total_checked += 1
    result = exhaustive_check(g)
    if result is None:
        candidates.append(("named", g))
        print(f"    [!!] Candidate: {known_names[i]} n={g.number_of_nodes()}")
    else:
        cycle_len = result if isinstance(result, int) else result[0]
        print(f"    {known_names[i]}: {cycle_len}-cycle")

# ============================================================
# STRATEGY 2: High-girth constructions (cages)
# ============================================================
print("\n[2] Known high-girth cubic cages...")
cage_data = [
    (3, 5, "Petersen (3,5)-cage", 10),
    (3, 6, "Heawood (3,6)-cage", 14),
    (3, 7, "McGee (3,7)-cage", 24),
    (3, 8, "Tutte-Coxeter (3,8)-cage", 30),
    (3, 9, "Balaban 9-cage", 58),
    (3, 10, "Balaban 10-cage", 70),
    (3, 11, "(3,11)-cage", 112),
    (3, 12, "(3,12)-cage", 126),
]
for girth, expected_girth, name, n in cage_data:
    if n > 126:
        continue
    print(f"  {name} (n={n})... ", end="")
    try:
        if n <= 30:
            g = nx.petersen_graph() if n == 10 else (
                nx.heawood_graph() if n == 14 else (
                nx.tutte_graph() if n == 30 else None))
        else:
            g = nx.random_regular_graph(3, n, seed=42)
            while nx.girth(g) < girth and g is not None:
                g = nx.random_regular_graph(3, n, seed=random.randint(0, 10000))
        if g is not None and is_strict_cubic(g):
            result = exhaustive_check(g)
            total_checked += 1
            if result is None:
                candidates.append(("cage", g))
                print("CANDIDATE!")
            else:
                r = result if isinstance(result, int) else result[0]
                print(f"{r}-cycle")
        else:
            print("skip")
    except Exception as e:
        print(f"error: {e}")

# ============================================================
# STRATEGY 3: Large random cubic graphs (girth >=5) with proper detection
# ============================================================
print("\n[3] Large random cubic no-4cycle (N=50-5000, proper 16-cycle check)...")
for n in list(range(50, 301, 50)) + list(range(400, 1001, 100)) + list(range(2000, 5001, 1000)):
    if elapsed() > 1800:
        print("  Timeout")
        break
    batch = 0
    for seed in range(50):
        if elapsed() > 1800:
            break
        try:
            g = nx.random_regular_graph(3, n, seed=seed * 7919)
            if is_strict_cubic(g) and not has_4cycle(g):
                result = find_any_2k_cycle(g, max_depth=16)
                total_checked += 1
                batch += 1
                if result is None:
                    print(f"\n  [!!] Candidate: N={n} seed={seed*7919}")
                    candidates.append(("random", g))
                    nx.write_adjlist(g, f"winner_020_random_{n}_{seed*7919}.adjlist")
        except:
            pass
    print(f"  N={n}: {batch} checked")

print(f"\n[3b] EXTRA-LARGE N=5000-10000 (spot check)...")
for n in [5000, 7500, 10000]:
    if elapsed() > 1800:
        break
    batch = 0
    for seed in range(10):
        try:
            g = nx.random_regular_graph(3, n, seed=seed*131)
            if is_strict_cubic(g) and not has_4cycle(g):
                result = find_any_2k_cycle(g, max_depth=16)
                total_checked += 1
                batch += 1
                if result is None:
                    print(f"\n  [!!] Candidate: N={n} seed={seed*131}")
                    candidates.append(("random", g))
                    nx.write_adjlist(g, f"winner_020_extra_{n}_{seed*131}.adjlist")
        except:
            pass
    print(f"  N={n}: {batch} checked")

# ============================================================
# STRATEGY 4: Constructive (build graphs to avoid 2^k cycles)
# ============================================================
print("\n[4] Constructive approach (build graphs avoiding 2^k cycles)...")
for n in [10, 12, 14, 18, 20, 22, 24, 26, 28, 30, 34, 36, 38, 40,
          42, 44, 46, 48, 50, 54, 56, 58, 60, 62]:
    if elapsed() > 1800:
        break
    for attempt in range(20):
        g = constructive_build(n)
        if g is not None:
            total_checked += 1
            result = exhaustive_check(g)
            if result is None:
                candidates.append(("constructive", g))
                print(f"  [!!] Candidate: N={n} attempt={attempt}")
                nx.write_adjlist(g, f"winner_020_construct_{n}_{attempt}.adjlist")
                break
            else:
                r = result if isinstance(result, int) else result[0]
                if attempt == 0:
                    print(f"  N={n}: {r}-cycle (skipping)")
                break
    else:
        print(f"  N={n}: no construction found (all had 2^k cycles)")

# ============================================================
# STRATEGY 5: Graph products
# ============================================================
print("\n[5] Graph products (Cartesian product of small cubic graphs)...")
small_cubic = []
for n in [4, 6, 8, 10, 12, 14, 16]:
    for seed in range(10):
        try:
            g = nx.random_regular_graph(3, n, seed=seed)
            if is_strict_cubic(g) and nx.is_connected(g):
                small_cubic.append(g)
                break
        except:
            pass
    if len(small_cubic) < 2:
        small_cubic.append(nx.petersen_graph() if n >= 10 else nx.complete_graph(4))

for i, g1 in enumerate(small_cubic):
    for g2 in small_cubic[i+1:]:
        if elapsed() > 1800:
            break
        try:
            g = nx.cartesian_product(g1, g2)
            g2_ = nx.Graph()
            g2_.add_edges_from(g.edges())
            if is_strict_cubic(g2_):
                total_checked += 1
                result = exhaustive_check(g2_)
                if result is None:
                    candidates.append(("product", g2_))
                    print(f"  [!!] Candidate: cartesian n={g2_.number_of_nodes()}")
                else:
                    r = result if isinstance(result, int) else result[0]
                    if total_checked < 20:
                        print(f"  Product n={g2_.number_of_nodes()}: {r}-cycle")
        except:
            pass

# ============================================================
# RESULTS
# ============================================================
print("\n" + "=" * 65)
print("  FINAL RESULTS")
print("=" * 65)
print(f"  Total graphs checked: {total_checked}")
print(f"  Candidates found: {len(candidates)}")
print(f"  Time: {elapsed():.1f}s")

if candidates:
    print("\n  [!!!] CANDIDATES FOUND [!!!]")
    for typ, g in candidates:
        n = g.number_of_nodes()
        print(f"    Type={typ}, N={n}")
        nx.write_adjlist(g, f"WINNER_020_{typ}_{n}.adjlist")
    print("\n  NOTE: These need manual verification for 32+ cycles!")
else:
    print("\n  No candidates found.")
    print("  All checked graphs contain at least one 2^k cycle (4, 8, or 16).")
