#!/usr/bin/env python
"""
search_024.py - Targeted 2-switch SA with FIXED cycle detection.
Strategy: find a 2^k cycle, then apply 2-switch to break it.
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

def find_2k_cycle(g, max_d=16):
    """Find a 2^k cycle. Returns (length, (start, cycle_nodes)) or None."""
    targets = {t for t in TARGETS if t <= max_d}
    if 4 in targets and has_4cycle(g):
        return (4, None)
    for start in g.nodes():
        for nb in g.neighbors(start):
            stack = [(nb, start, [start, nb], {start, nb})]
            while stack:
                curr, par, path, vis = stack.pop()
                L = len(path)
                for nxt in g.neighbors(curr):
                    if nxt == par: continue
                    if nxt == start and L in targets:
                        return (L, path)
                    if nxt not in vis and L < max_d:
                        stack.append((nxt, curr, path + [nxt], vis | {nxt}))
    return None

def fitness(g):
    """Return 0 if no 2^k cycle <= 16, else positive (lower = better)."""
    if has_4cycle(g):
        return 1000
    return 0 if find_2k_cycle(g, 16) is None else 100

def two_switch_break_cycle(g, cycle_path, rng):
    """
    Apply a 2-switch that breaks the given cycle.
    Cycle_path = [v0, v1, ..., vk-1] where vk-1 connects back to v0.
    Try to find a 2-switch involving edges on this cycle and edges off it.
    """
    if cycle_path is None or len(cycle_path) < 4:
        return two_switch_random(g, rng)

    n = len(cycle_path)
    cycle_edges = set()
    for i in range(n):
        cycle_edges.add(tuple(sorted([cycle_path[i], cycle_path[(i+1)%n]])))

    edges = list(g.edges())
    rng.shuffle(edges)

    for e1 in edges:
        if tuple(sorted(e1)) not in cycle_edges:
            continue
        a, b = e1
        for e2 in edges:
            if tuple(sorted(e2)) not in cycle_edges:
                continue
            if e2 == e1: continue
            c, d = e2
            if len({a, b, c, d}) < 4: continue

            # Find a 2-switch candidate involving edges e1, e2 and two other edges
            for e3 in edges:
                if e3 == e1 or e3 == e2: continue
                if tuple(sorted(e3)) in cycle_edges: continue
                x, y = e3
                for e4 in edges:
                    if e4 in (e1, e2, e3): continue
                    u, v = e4

                    # Try multiple replacement strategies
                    for (p, q), (r, s) in [((a, c), (b, d)),
                                            ((a, d), (b, c)),
                                            ((a, x), (b, y)),
                                            ((a, y), (b, x)),
                                            ((c, x), (d, y)),
                                            ((c, y), (d, x))]:
                        if len({p, q, r, s}) < 4: continue
                        if g.has_edge(p, q) or g.has_edge(r, s): continue

                        g.remove_edges_from([e1, e2])
                        g.add_edges_from([(p, q), (r, s)])
                        if has_4cycle(g) or find_2k_cycle(g, 16) is not None:
                            g.remove_edges_from([(p, q), (r, s)])
                            g.add_edges_from([e1, e2])
                            continue
                        return True
    return False

def two_switch_random(g, rng):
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
            return g
        except:
            pass
    return None

def try_high_girth(n, rng):
    """Try to construct a cubic graph with girth >= 5."""
    for seed in range(1000):
        try:
            g = nx.random_regular_graph(3, n, seed=seed * 7919 + n)
            if nx.is_connected(g) and not has_4cycle(g):
                return g
        except:
            pass
    return None

T0 = time.time()
print("=" * 65)
print("  search_024: Targeted 2-switch SA (break specific 2^k cycles)")
print("=" * 65)

rng = random.Random(271)
total_checked = 0
candidates = []

# Strategy 1: Start from high-girth graphs and try to eliminate 8/16 cycles
print("\n[1] High-girth cubic graphs (girth >=5), targeted SA...")
for n in [30, 36, 42, 48, 54, 60, 70, 84, 100, 126, 150, 200]:
    if time.time() - T0 > 1800:
        break

    g = try_high_girth(n, rng)
    if g is None:
        print(f"  N={n}: no high-girth graph found")
        continue

    total_checked += 1
    fitness_current = fitness(g)
    print(f"  N={n}: initial fitness={fitness_current}")

    if fitness_current == 0:
        candidates.append(("highgirth", g))
        print(f"    [!!] CANDIDATE: N={n}")
        nx.write_adjlist(g, f"winner_024_hg_{n}.adjlist")
        continue

    # SA loop
    best_g = g.copy()
    best_fit = fitness_current

    for step in range(5000):
        if time.time() - T0 > 1800:
            break

        cycle_info = find_2k_cycle(g, 16)
        if cycle_info is None:
            candidates.append(("SA", g))
            print(f"    [!!] CANDIDATE after {step} steps: N={n}")
            nx.write_adjlist(g, f"winner_024_sa_{n}.adjlist")
            break

        h = g.copy()
        if not two_switch_break_cycle(h, cycle_info[1], rng):
            if not two_switch_random(h, rng):
                continue

        fit = fitness(h)
        if fit < fitness_current:
            g = h
            fitness_current = fit
            if fit < best_fit:
                best_fit = fit
                best_g = h.copy()
                if fit <= 1:
                    print(f"    Progress N={n} step={step}: fitness={fit}")
        elif rng.random() < 0.05:
            g = h
            fitness_current = fit

    if fitness_current > 0:
        fit_str = f"fitness={fitness_current}"
        if has_4cycle(g):
            fit_str += " [4-cycle]"
        else:
            c = find_2k_cycle(g, 16)
            fit_str += f" [{c[0]}-cycle]" if c else ""
        print(f"  N={n}: SA finished -> {fit_str}")

# Strategy 2: Direct random search with fixed detector (no SA)
print("\n[2] Direct random search (N=100-10000, no 4-cycle filter)...")
for n in [100, 200, 500, 1000, 2000, 5000, 10000]:
    if time.time() - T0 > 1800:
        break
    batch = 0
    for seed in range(30):
        try:
            g = nx.random_regular_graph(3, n, seed=seed*7919)
            total_checked += 1
            batch += 1
            if not has_4cycle(g):
                c = find_2k_cycle(g, 16)
                if c is None:
                    candidates.append(("direct", g))
                    print(f"  [!!] CANDIDATE: N={n} seed={seed*7919}")
                    nx.write_adjlist(g, f"winner_024_direct_{n}_{seed}.adjlist")
        except:
            pass
    print(f"  N={n}: {batch} checked")
    if batch > 0:
        print(f"    with girth>=5: ...", flush=True)

print("\n" + "=" * 65)
print("  RESULTS")
print("=" * 65)
print(f"  Total: {total_checked}, Candidates: {len(candidates)}, Time: {time.time()-T0:.1f}s")

if candidates:
    print("\n  [!!!] CANDIDATES [!!!]")
    for typ, g in candidates:
        print(f"    {typ}: n={g.number_of_nodes()}")
else:
    print("\n  No candidates found.")
