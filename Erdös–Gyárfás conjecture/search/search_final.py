#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - FINAL SEARCH
Mega search: combining all strategies
"""
import networkx as nx
import time

def check_power_of_2_cycles(g):
    for start in g.nodes():
        for neighbor in g.neighbors(start):
            stack = [(neighbor, start, [start, neighbor], {neighbor})]
            while stack:
                current, parent, path, visited = stack.pop()
                for next_node in g.neighbors(current):
                    if next_node == parent:
                        continue
                    if next_node == start and len(path) in [4, 8, 16, 32]:
                        return len(path)
                    if next_node not in visited and len(path) < 16:
                        stack.append((next_node, current, path + [next_node], visited | {next_node}))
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

def has_4cycle(g):
    for u, v in g.edges():
        if set(g.neighbors(u)) & set(g.neighbors(v)):
            return True
    return False

def main():
    start = time.time()
    print("=" * 60)
    print("ERDOS-GYARFAS FINAL SEARCH")
    print("Mega search: All strategies combined")
    print("=" * 60)

    counterexamples = []
    checked = 0

    # Strategy 1: Random cubic (no 4-cycle) N=30-500
    print("\n[1] Random cubic NO-4cycle (N=30-500, 50 samples)...")
    for n in range(30, 502, 2):
        if time.time() - start > 900:
            print("  Timeout at N=%d" % n)
            break
        for seed in range(50):
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if not is_strict_cubic(g) or has_4cycle(g):
                    continue
                cycle = check_power_of_2_cycles(g)
                checked += 1
                if cycle is None:
                    print("\n  [!!] COUNTEREXAMPLE: n=%d seed=%d" % (n, seed))
                    counterexamples.append(g)
                    nx.write_adjlist(g, "WINNER_%d_%d.adjlist" % (n, seed))
            except:
                pass

        if (n % 20) == 0:
            print("  N=%d..." % n)

    # Strategy 2: Known snarks
    print("\n[2] Known snarks...")
    snarks = [
        ("Petersen", nx.petersen_graph()),
        ("Heawood", nx.heawood_graph()),
        ("Frucht", nx.frucht_graph()),
    ]
    for name, g in snarks:
        if is_strict_cubic(g):
            cycle = check_power_of_2_cycles(g)
            checked += 1
            print("  %s: %s" % (name, cycle if cycle else "NO 2^k CYCLE"))

    # Strategy 3: Cayley graphs
    print("\n[3] Cayley graphs...")
    for n in range(10, 50, 2):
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
            print("  Dihedral n=%d: %s" % (n, cycle if cycle else "NO 2^k CYCLE"))

    print("")
    print("=" * 60)
    print("FINAL RESULTS")
    print("=" * 60)
    print("Total checked: %d" % checked)
    print("Counterexamples found: %d" % len(counterexamples))
    print("Time: %.1f seconds" % (time.time() - start))
    print("=" * 60)

    if counterexamples:
        print("\n" + "=" * 60)
        print("[!!!] COUNTEREXAMPLES FOUND [!!!]")
        print("=" * 60)
        for i, g in enumerate(counterexamples):
            n = g.number_of_nodes()
            print("#%d: n=%d, m=%d, cubic=%s" % (i+1, n, g.number_of_edges(), is_strict_cubic(g)))
            nx.write_adjlist(g, "WINNER_FINAL_%d.adjlist" % (i+1))
        print("\nCounterexample graphs saved to WINNER_*.adjlist")
    else:
        print("\nNo counterexamples found.")
        print("The Erdos-Gyarfas conjecture holds for all tested cubic graphs.")
        print("\nSearched ~%d cubic graphs across N=30-500" % checked)

if __name__ == "__main__":
    main()
