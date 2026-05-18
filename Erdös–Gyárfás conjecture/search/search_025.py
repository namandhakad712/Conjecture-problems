#!/usr/bin/env python
"""
search_025.py - Generalized Petersen graphs GP(n,k) + Blowup constructions.
Fast exhaustive search across parametric families.
"""
import networkx as nx
import time, math

TARGETS = {4, 8, 16, 32, 64, 128}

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
                    if nxt == par: continue
                    if nxt == start and L in targets:
                        return L
                    if nxt not in vis and L < max_d:
                        stack.append((nxt, curr, L + 1, vis | {nxt}))
    return None

def verify_no_2k(g, max_d=16):
    n = g.number_of_nodes()
    if n % 2 == 1: return None
    if g.number_of_edges() != (n * 3) // 2: return None
    for v in g.nodes():
        if g.degree(v) != 3: return None
    return find_2k(g, max_d)

def generalized_petersen(n, k):
    """GP(n,k): 2n vertices, cubic."""
    g = nx.Graph()
    for i in range(n):
        g.add_edge(i, (i+1)%n)
        g.add_edge(i + n, ((i+k)%n) + n)
        g.add_edge(i, i + n)
    return g

def blowup_petersen(n, k, copies):
    """Create a graph by taking copies of GP(n,k) and connecting them."""
    g = nx.Graph()
    base = generalized_petersen(n, k)
    base_nodes = list(range(2*n))
    for c in range(copies):
        offset = c * 2 * n
        for u, v in base.edges():
            g.add_edge(u + offset, v + offset)
    for c in range(copies - 1):
        for i in range(n):
            g.add_edge(i + c*2*n, i + (c+1)*2*n)
    if not verify_no_2k(g, 16):
        return g
    return None

def cubic_from_cycle_chords(n, chord_set):
    """Build cubic graph from n-cycle with specific chords."""
    if n % 2 == 1: return None
    g = nx.Graph()
    for i in range(n):
        g.add_edge(i, (i+1)%n)
    needed = n // 2 - 1
    added = 0
    for i, j in chord_set:
        if added >= needed: break
        if i == j or abs(i-j) % n <= 1 or abs(i-j) % n >= n-1: continue
        if g.degree(i) < 3 and g.degree(j) < 3:
            g.add_edge(i, j)
            added += 1
    if added == needed and verify_no_2k(g, 16) is not None:
        return g
    return None

T0 = time.time()
print("=" * 65)
print("  search_025: Generalized Petersen + Parametric Families")
print("=" * 65)

total_checked = 0
candidates = []

# Strategy 1: Generalized Petersen graphs GP(n,k)
print("\n[1] Generalized Petersen graphs GP(n,k)...")
checked_gp = 0
for n in range(3, 500):
    if time.time() - T0 > 600: break
    for k in range(1, n//2 + 1):
        if math.gcd(n, k) != 1 and k > 1: continue
        if n % 2 == 0 and k == n//2: continue
        g = generalized_petersen(n, k)
        total_checked += 1
        checked_gp += 1
        result = verify_no_2k(g, 16)
        if result is None:
            candidates.append(("GP", g))
            print(f"  [!!] GP({n},{k}): candidate!")
            nx.write_adjlist(g, f"winner_025_GP_{n}_{k}.adjlist")
    if n % 50 == 0:
        print(f"  n up to {n}: {checked_gp} GP graphs checked, {len(candidates)} candidates")

# Strategy 2: Cycle with systematic chord patterns
print("\n[2] Cycle + chord patterns...")
chord_patterns = {
    "opposite": lambda n: [(i, (i + n//2) % n) for i in range(n//2)],
    "skip2": lambda n: [(i, (i+2) % n) for i in range(n)],
    "skip3": lambda n: [(i, (i+3) % n) for i in range(n)],
    "skip5": lambda n: [(i, (i+5) % n) for i in range(n)],
}
for n in [10, 12, 14, 18, 20, 22, 24, 26, 28, 30, 34, 36, 38, 40,
          42, 44, 46, 48, 50, 54, 58, 60, 62, 66, 70, 74, 78, 84, 90, 100]:
    if time.time() - T0 > 600: break
    if n % 2 == 1: continue
    for pname, pattern_fn in chord_patterns.items():
        chords = pattern_fn(n)
        g = cubic_from_cycle_chords(n, chords)
        if g is not None:
            total_checked += 1
            result = verify_no_2k(g, 16)
            if result is None:
                candidates.append(("chord", g))
                print(f"  [!!] {pname} N={n}: candidate!")
                nx.write_adjlist(g, f"winner_025_{pname}_{n}.adjlist")
    if n <= 50:
        print(f"  N={n}: chord patterns done")

# Strategy 3: Blowup of small graphs (chord - out)
print("\n[3] Blowup / copying construction...")
for n in [5, 6, 7, 8, 9, 10]:
    for k in range(1, n//2 + 1):
        if math.gcd(n, k) != 1: continue
        for copies in [2, 3, 4]:
            if time.time() - T0 > 600: break
            g = blowup_petersen(n, k, copies)
            if g:
                total_checked += 1
                result = verify_no_2k(g, 16)
                if result is None:
                    candidates.append(("blowup", g))
                    print(f"  [!!] Blowup GP({n},{k})x{copies}: candidate!")

# Strategy 4: Structured random chord enumeration (small N, many attempts)
print("\n[4] Structured random chords on cycles (N=10-60, many attempts)...")
for n in [10, 12, 14, 18, 20, 22, 24, 26, 28, 30, 34, 36, 38, 40, 42, 44, 48, 50, 54, 58, 60]:
    if time.time() - T0 > 600: break
    if n % 2 == 1: continue
    found_any_cubic = False
    for _ in range(500):
        if time.time() - T0 > 600: break
        g = None
        try:
            g = nx.random_regular_graph(3, n, seed=abs(hash(f"seed{n}_{_}")) % (2**31))
        except: continue
        if g is None or not nx.is_connected(g): continue
        total_checked += 1
        if not has_4cycle(g):
            found_any_cubic = True
            result = find_2k(g, 16)
            if result is None:
                candidates.append(("random", g))
                print(f"  [!!] Random N={n} seed={_}: candidate!")
                nx.write_adjlist(g, f"winner_025_rand_{n}_{_}.adjlist")
    if n <= 30:
        print(f"  N={n}: {500} random graphs, any_high_girth={found_any_cubic}")

print("\n" + "=" * 65)
print("  RESULTS")
print("=" * 65)
print(f"  Total: {total_checked}, Candidates: {len(candidates)}")
print(f"  Time: {time.time()-T0:.1f}s")

if candidates:
    print("\n  [!!!] CANDIDATES FOUND [!!!]")
    for typ, g in candidates:
        n = g.number_of_nodes()
        print(f"    {typ}: N={n}")
        nx.write_adjlist(g, f"WINNER_025_{typ}_{n}.adjlist")
else:
    print("\n  No candidates found.")
