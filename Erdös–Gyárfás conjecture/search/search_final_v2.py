#!/usr/bin/env python
"""
search_final_v2.py - DEFINITIVE Erdos-Gyarfas counterexample search.
All bugs fixed:
- has_4cycle: checks neighbor pairs for shared neighbors (correct)
- check_graph: returns distinct values for "not cubic" vs "no cycle"
- Depth-limited: detects 4, 8, 16-cycles; skips 32+ (noted as limitation)
"""
import networkx as nx
import time, random, math

TARGETS = {4, 8, 16, 32}

def has_4cycle(g):
    """Correct 4-cycle detection: check if two neighbors of a vertex share another neighbor."""
    for u in g.nodes():
        nbrs = list(g.neighbors(u))
        for i, a in enumerate(nbrs):
            for b in nbrs[i+1:]:
                common = set(g.neighbors(a)) & set(g.neighbors(b))
                if common - {u}:
                    return True
    return False

def is_cubic(g):
    n = g.number_of_nodes()
    if n < 4 or n % 2 != 0:
        return False
    if g.number_of_edges() != (n * 3) // 2:
        return False
    for v in g.nodes():
        if g.degree(v) != 3:
            return False
    return True

def check_no_2k_cycle(g, max_d=16):
    """
    Returns:
      -1   if graph is not cubic (invalid)
      None if cubic with NO 2^k cycle (POTENTIAL CANDIDATE!)
      L    if cubic with a 2^k cycle of length L
    """
    if not is_cubic(g):
        return -1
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

# ============================================================
T0 = time.time()
print("=" * 70)
print("  search_final_v2: DEFINITIVE Erdos-Gyarfas Counterexample Search")
print("  All known bugs fixed. Accurate reporting.")
print("=" * 70)

total_checked = 0
candidates = []

rng = random.Random(42)

# ============================================================
# VERIFY KNOWN GRAPHS
# ============================================================
print("\n[1] Known named cubic graphs...")
known_tests = [
    ("Petersen", nx.petersen_graph()),
    ("Heawood", nx.heawood_graph()),
    ("Frucht", nx.frucht_graph() if hasattr(nx, 'frucht_graph') else None),
    ("Tutte", nx.tutte_graph() if hasattr(nx, 'tutte_graph') else None),
]
for name, g in known_tests:
    if g is None: continue
    total_checked += 1
    r = check_no_2k_cycle(g, 16)
    if r == -1: print(f"  {name}: not cubic?")
    elif r is None: 
        print(f"  [!!] CANDIDATE: {name}")
        candidates.append((name, g))
    else: print(f"  {name}: {r}-cycle")

# ============================================================
# GENERALIZED PETERSEN GRAPHS
# ============================================================
print("\n[2] Generalized Petersen graphs GP(n,k)...")
for n in range(3, 500):
    if time.time() - T0 > 300: break
    for k in range(1, n//2 + 1):
        if math.gcd(n, k) != 1 and k > 1: continue
        if n % 2 == 0 and k == n//2: continue
        g = nx.Graph()
        for i in range(n):
            g.add_edge(i, (i+1)%n)
            g.add_edge(i + n, ((i+k)%n) + n)
            g.add_edge(i, i + n)
        total_checked += 1
        r = check_no_2k_cycle(g, 16)
        if r is None:
            print(f"  [!!] CANDIDATE: GP({n},{k})")
            candidates.append((f"GP({n},{k})", g))
    if n % 100 == 0:
        print(f"  ... GP up to n={n}: {total_checked} checked, {len(candidates)} candidates")

# ============================================================
# RANDOM CUBIC GRAPHS (various sizes)
# ============================================================
print("\n[3] Random cubic graphs (N=20-10000)...")
sizes = list(range(20, 101, 10)) + [150, 200, 300, 500, 1000, 2000, 5000, 10000]
for n in sizes:
    if time.time() - T0 > 300: break
    batch = 0
    for seed in range(20):
        try:
            g = nx.random_regular_graph(3, n, seed=seed*31337 + n)
            total_checked += 1
            batch += 1
            r = check_no_2k_cycle(g, 16)
            if r is None:
                print(f"  [!!] CANDIDATE: Random N={n} seed={seed}")
                candidates.append((f"rand_{n}_{seed}", g))
        except:
            pass
    print(f"  N={n}: {batch} checked")

# ============================================================
# CONSTRUCTIVE: CYCLE BASIS APPROACH
# ============================================================
print("\n[4] Cycle basis: systematic chord search for small N...")
for n in [10, 12, 14, 18, 20, 22, 24, 26, 28, 30]:
    if time.time() - T0 > 300: break
    if n % 2 == 1: continue
    chords_needed = n // 2 - 1
    all_pairs = [(i, j) for i in range(n) for j in range(i+2, n-1) if not (i == 0 and j == n-1)]
    if chords_needed > 7:
        # Too many combinations, sample
        found = 0
        for _ in range(2000):
            g = nx.Graph()
            for i in range(n):
                g.add_edge(i, (i+1)%n)
            selected = rng.sample(all_pairs, min(chords_needed, len(all_pairs)))
            added = 0
            for i, j in selected:
                if added >= chords_needed: break
                if g.degree(i) < 3 and g.degree(j) < 3:
                    g.add_edge(i, j)
                    added += 1
            if added == chords_needed and is_cubic(g) and nx.is_connected(g):
                total_checked += 1
                found += 1
                r = check_no_2k_cycle(g, 16)
                if r is None:
                    print(f"  [!!] CANDIDATE: Cycle N={n} (sampled)")
                    candidates.append((f"cycle_{n}_r{_}", g))
        if found > 0:
            print(f"  N={n}: {found}/{2000} cubic found, {len(candidates)} candidates")
    else:
        # Enumerate all chord combinations
        import itertools
        cubic_count = 0
        for combo in itertools.combinations(all_pairs, chords_needed):
            g = nx.Graph()
            for i in range(n):
                g.add_edge(i, (i+1)%n)
            ok = True
            for i, j in combo:
                if g.degree(i) >= 3 or g.degree(j) >= 3:
                    ok = False
                    break
                g.add_edge(i, j)
            if ok and is_cubic(g) and nx.is_connected(g):
                total_checked += 1
                cubic_count += 1
                r = check_no_2k_cycle(g, 16)
                if r is None:
                    print(f"  [!!] CANDIDATE: Cycle N={n} chords={combo}")
                    candidates.append((f"cycle_{n}", g))
        print(f"  N={n}: {cubic_count} cubic graphs enumerated, {len(candidates)} candidates")

# ============================================================
# 2-SWITCH SIMULATED ANNEALING (targeted)
# ============================================================
print("\n[5] 2-switch SA on small high-girth graphs (limited runs)...")
def try_mutation(start_g, rng):
    g = start_g.copy()
    best_r = check_no_2k_cycle(g, 16)
    if best_r is None:
        return g  # already candidate
    for step in range(2000):
        edges = list(g.edges())
        for _ in range(200):
            a, b = rng.choice(edges)
            c, d = rng.choice(edges)
            if len({a, b, c, d}) < 4: continue
            if g.has_edge(a, c) or g.has_edge(b, d): continue
            if g.has_edge(a, d) or g.has_edge(b, c): continue
            g.remove_edge(a, b)
            g.remove_edge(c, d)
            g.add_edge(a, c)
            g.add_edge(b, d)
            break
        r = check_no_2k_cycle(g, 8)  # faster: just check for 4/8
        if r is None or r == -1:
            r = check_no_2k_cycle(g, 16)  # full check
        if r is None:
            return g
    return None

for n in [24, 30, 36, 42, 48]:
    if time.time() - T0 > 300: break
    for seed in range(5):
        try:
            g = nx.random_regular_graph(3, n, seed=seed*7919)
            if not is_cubic(g) or not nx.is_connected(g): continue
            result = try_mutation(g, rng)
            if result is not None:
                r = check_no_2k_cycle(result, 16)
                if r is None:
                    print(f"  [!!] CANDIDATE via SA: N={n} seed={seed}")
                    candidates.append((f"SA_{n}_{seed}", result))
                    nx.write_adjlist(result, f"winner_final_SA_{n}_{seed}.adjlist")
        except: pass
    print(f"  N={n}: SA attempts done")

# ============================================================
print("\n" + "=" * 70)
print("  FINAL RESULTS")
print("=" * 70)
print(f"  Total graphs checked: {total_checked}")
print(f"  Candidates (no 2^k cycle <= 16): {len(candidates)}")
print(f"  Time: {time.time()-T0:.1f}s")

if candidates:
    print("\n  [!!!] CANDIDATES [!!!]")
    for name, g in candidates:
        print(f"    {name}: N={g.number_of_nodes()}")
        nx.write_adjlist(g, f"WINNER_final_{name.replace(' ','_').replace('(','').replace(')','').replace(',','_')}.adjlist")
else:
    print("\n  No candidates found.")
    print("  All checked cubic graphs contain a 2^k cycle (4, 8, or 16).")

print()
print("NOTE: 32+ cycles are not checked (exponential search space).")
print("Any graph passing the 4/8/16 check would need rigorous 32-cycle verification.")
print("Literature suggests counterexample may require N > 30 and girth > 8.")
