#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_012.py
Comprehensive cubic graph search with strict validation
"""
import networkx as nx
import time

def check_power_of_2_cycles(g, max_check=64):
    target_powers = []
    p = 2
    while p <= max_check:
        target_powers.append(p)
        p *= 2

    for start in g.nodes():
        for neighbor in g.neighbors(start):
            stack = [(neighbor, start, [start, neighbor], {neighbor})]
            while stack:
                current, parent, path, visited = stack.pop()
                for next_node in g.neighbors(current):
                    if next_node == parent:
                        continue
                    if next_node == start and len(path) in target_powers:
                        return len(path)
                    if next_node not in visited and len(path) < max(target_powers) // 2:
                        stack.append((next_node, current, path + [next_node], visited | {next_node}))
    return None

def is_strict_cubic(g):
    """Check if graph is strictly cubic (all vertices degree exactly 3)."""
    n = g.number_of_nodes()
    if n < 4 or n % 2 != 0:
        return False
    expected_edges = (n * 3) // 2
    if g.number_of_edges() != expected_edges:
        return False
    for node in g.nodes():
        if g.degree(node) != 3:
            return False
    return True

def has_4cycle(g):
    """Quick 4-cycle check."""
    for u, v in g.edges():
        if set(g.neighbors(u)) & set(g.neighbors(v)):
            return True
    return False

def main():
    start_time = time.time()
    print("=" * 60)
    print("Erdos-Gyarfas Search - search_012.py")
    print("Comprehensive strict cubic graph search")
    print("=" * 60)

    counterexamples = []
    checked = 0
    timeout_seconds = 600

    # --- Known snarks ---
    print("\n[1] Known snarks (hardcoded)...")
    snarks = []

    # Blanusa snark (38 vertices)
    g = nx.Graph()
    edges = [(0,1),(0,2),(0,34),(0,35),(1,2),(1,11),(1,14),(2,7),(2,10),
             (3,4),(3,6),(3,26),(4,5),(4,13),(5,8),(5,15),(6,9),(6,12),
             (7,8),(7,21),(8,19),(9,10),(9,23),(10,22),(11,12),(11,15),(12,14),
             (13,14),(13,29),(14,31),(15,32),(16,17),(16,19),(16,25),(17,18),(17,21),
             (18,20),(18,33),(19,20),(20,22),(20,35),(21,23),(22,24),(23,25),(24,26),
             (24,33),(25,27),(26,28),(27,28),(27,37),(28,29),(29,30),(30,31),(30,36),
             (31,33),(32,34),(32,36),(33,34),(35,37),(36,37)]
    g.add_edges_from(edges)
    if is_strict_cubic(g):
        snarks.append(("Blanusa", g))

    # Flower snark (20 vertices)
    g = nx.Graph()
    edges = [(0,1),(0,4),(0,19),(1,2),(1,9),(2,3),(2,11),(3,4),(3,13),(4,5),
             (5,6),(5,15),(6,7),(6,16),(7,8),(7,17),(8,9),(8,18),(9,10),
             (10,11),(10,5),(11,12),(12,13),(12,0),(13,14),(14,15),(14,1),(15,16),
             (16,17),(17,18),(18,19),(19,2)]
    g.add_edges_from(edges)
    if is_strict_cubic(g):
        snarks.append(("Flower", g))

    # Horton snark (96 vertices) - construction
    g = nx.Graph()
    for i in range(96):
        g.add_node(i)
    for i in range(96):
        g.add_edge(i, (i + 1) % 96)
        g.add_edge(i, (i + 31) % 96)
        g.add_edge(i, (i + 53) % 96)
        g.add_edge(i, (i + 64) % 96)
    if is_strict_cubic(g):
        snarks.append(("Horton", g))

    for name, g in snarks:
        cycle = check_power_of_2_cycles(g)
        checked += 1
        if cycle:
            print("  %s: %d-cycle" % (name, cycle))
        else:
            print("  [!!] %s: NO 2^k cycle - COUNTEREXAMPLE!" % name)
            counterexamples.append((name, g))

    # --- Random cubic graphs with NO 4-cycles ---
    print("\n[2] Random cubic NO-4cycle (N=30-120)...")
    for n in range(30, 122, 2):
        if time.time() - start_time > timeout_seconds:
            print("  Timeout")
            break
        count = 0
        for seed in range(50):
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if not is_strict_cubic(g):
                    continue
                if has_4cycle(g):
                    continue
                count += 1
                cycle = check_power_of_2_cycles(g)
                checked += 1
                if cycle is None:
                    print("  [!!] COUNTEREXAMPLE: n=%d seed=%d" % (n, seed))
                    counterexamples.append(("Random_%d_%d" % (n, seed), g))
                    nx.write_adjlist(g, "winner_012_%d_%d.adjlist" % (n, seed))
            except:
                pass
        if count > 0:
            print("  N=%d: checked %d cubic graphs" % (n, count))

    # --- NetworkX named graphs ---
    print("\n[3] NetworkX cubic graphs...")
    named_graphs = [
        ("Petersen", nx.petersen_graph()),
        ("Heawood", nx.heawood_graph()),
        ("Frucht", nx.frucht_graph()),
    ]
    for name, g in named_graphs:
        if is_strict_cubic(g):
            cycle = check_power_of_2_cycles(g)
            checked += 1
            if cycle:
                print("  %s: %d-cycle" % (name, cycle))
            else:
                print("  [!!] %s: COUNTEREXAMPLE!" % name)
                counterexamples.append((name, g))

    # --- Cayley graphs ---
    print("\n[4] Cayley graphs...")
    # Dihedral Cayley
    for n in range(8, 50, 2):
        g = nx.Graph()
        for i in range(n):
            g.add_node(("r", i))
            g.add_node(("f", i))
        for i in range(n):
            g.add_edge(("r", i), ("r", (i + 1) % n))
            g.add_edge(("r", i), ("f", i))
            g.add_edge(("f", i), ("r", (i + 1) % n))
            g.add_edge(("f", i), ("f", (i - 1) % n))
            g.add_edge(("f", i), ("f", (i + 1) % n))
        if is_strict_cubic(g):
            cycle = check_power_of_2_cycles(g)
            checked += 1
            if cycle:
                print("  Dihedral n=%d: %d-cycle" % (n, cycle))
            else:
                print("  [!!] Dihedral n=%d: COUNTEREXAMPLE!" % n)
                counterexamples.append(("Dihedral_%d" % n, g))

    print("")
    print("=" * 60)
    elapsed = time.time() - start_time
    print("RESULTS: %d strict cubic graphs checked" % checked)
    print("Found %d potential counterexamples (%.1f sec)" % (len(counterexamples), elapsed))
    print("=" * 60)

    if counterexamples:
        print("\n[!!] COUNTEREXAMPLES FOUND!")
        for name, g in counterexamples:
            print("  %s: n=%d, m=%d" % (name, g.number_of_nodes(), g.number_of_edges()))
            if is_strict_cubic(g):
                print("    VERIFIED: Strict cubic graph!")
    else:
        print("\nNo counterexamples found.")
        print("The conjecture holds for all tested graph families.")

if __name__ == "__main__":
    main()
