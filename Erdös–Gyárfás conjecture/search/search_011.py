#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_011.py
Very large random cubic + graph products + subdivisions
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
                    if next_node == start and len(path) in [4, 8, 16, 32, 64]:
                        return len(path)
                    if next_node not in visited and len(path) < 32:
                        stack.append((next_node, current, path + [next_node], visited | {next_node}))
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

def has_4cycle(g):
    for u, v in g.edges():
        if set(g.neighbors(u)) & set(g.neighbors(v)):
            return True
    return False

def subdivide_edges(g, iterations=1):
    """Subdivide each edge once."""
    result = g.copy()
    for _ in range(iterations):
        edges = list(result.edges())
        new_edges = []
        for u, v in edges:
            w = result.number_of_nodes()
            result.add_node(w)
            new_edges.append((u, w))
            new_edges.append((w, v))
        result.remove_edges_from(edges)
        result.add_edges_from(new_edges)
    return result

def main():
    start_time = time.time()
    print("Erdos-Gyarfas search_011")
    print("Very large cubic + subdivisions")
    print("=" * 50)

    counterexamples = []
    checked = 0
    timeout_seconds = 600

    print("[1] Subdivisions of Petersen/Heawood...")
    bases = [nx.petersen_graph(), nx.heawood_graph()]
    for base in bases:
        for iters in range(1, 4):
            g = subdivide_edges(base, iters)
            cycle = check_power_of_2_cycles(g)
            checked += 1
            if cycle is None:
                print("  [!!] COUNTEREXAMPLE: %s subdivision %d" % (base.name, iters))
                counterexamples.append(g)

    print("[2] Graph products...")
    products = [
        ("Petersen x C4", nx.cartesian_product(nx.petersen_graph(), nx.cycle_graph(4))),
        ("C6 x C4", nx.cartesian_product(nx.cycle_graph(6), nx.cycle_graph(4))),
        ("C8 x C4", nx.cartesian_product(nx.cycle_graph(8), nx.cycle_graph(4))),
    ]
    for name, g in products:
        cycle = check_power_of_2_cycles(g)
        checked += 1
        if cycle is None:
            print("  [!!] COUNTEREXAMPLE: %s" % name)
            counterexamples.append(g)
        else:
            print("  %s: %d-cycle" % (name, cycle))

    print("[3] Large random cubic N=100-200 (10 samples each)...")
    for n in range(100, 202, 10):
        if time.time() - start_time > timeout_seconds:
            print("  Timeout reached")
            break
        found = 0
        for seed in range(10):
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if not is_cubic(g) or has_4cycle(g):
                    continue
                cycle = check_power_of_2_cycles(g)
                checked += 1
                found += 1
                if cycle is None:
                    print("  [!!] COUNTEREXAMPLE: n=%d seed=%d" % (n, seed))
                    counterexamples.append(g)
            except:
                pass
        if found > 0:
            print("  N=%d: checked %d cubic graphs" % (n, found))

    print("=" * 50)
    elapsed = time.time() - start_time
    print("RESULTS: %d checked, %d candidates (%.1f sec)" % (checked, len(counterexamples), elapsed))
    print("=" * 50)

    if counterexamples:
        for i, g in enumerate(counterexamples):
            print("  Candidate #%d: n=%d" % (i+1, g.number_of_nodes()))

if __name__ == "__main__":
    main()
