#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_005.py
Focused search on high-value graph families (optimized)
"""
import random
import networkx as nx

def check_power_of_2_cycles(g, max_check=64):
    target_powers = []
    p = 2
    while p <= max_check:
        target_powers.append(p)
        p *= 2

    all_nodes = list(g.nodes())
    max_depth = min(max(target_powers) // 2, 30)

    for start in all_nodes:
        for neighbor in g.neighbors(start):
            stack = [(neighbor, start, [start, neighbor], {neighbor})]
            while stack:
                current, parent, path, visited = stack.pop()
                for next_node in g.neighbors(current):
                    if next_node == parent:
                        continue
                    path_len = len(path)
                    if next_node == start:
                        if path_len in target_powers:
                            return path_len
                    elif next_node not in visited and path_len < max_depth:
                        stack.append((next_node, current, path + [next_node], visited | {next_node}))
    return None

def generate_random_cubic_no_4cycle(n, attempts=100):
    found = []
    for seed in range(attempts):
        try:
            g = nx.random_regular_graph(3, n, seed=seed)
            has_4 = False
            for u, v in g.edges():
                if set(g.neighbors(u)) & set(g.neighbors(v)):
                    has_4 = True
                    break
            if not has_4:
                found.append(g)
        except:
            pass
    return found

def generate_torus_grid(m, n):
    try:
        g = nx.grid_2d_graph(m, n, periodic=True)
        return nx.convert_node_labels_to_integers(g)
    except:
        return None

def check_counterexample(g):
    result = check_power_of_2_cycles(g, max_check=64)
    return (True, None) if result is None else (False, result)

def main():
    print("=" * 60)
    print("Erdos-Gyarfas Search - search_005.py")
    print("Optimized: large random cubic (no 4-cycles)")
    print("=" * 60)

    counterexamples = []
    all_graphs = []

    print("[1] Large random cubic without 4-cycles (N=60-80)...")
    for n in range(60, 82, 2):
        graphs = generate_random_cubic_no_4cycle(n, attempts=200)
        all_graphs.extend(graphs)

    print("[2] Torus grids (4x4 to 7x7)...")
    for m in range(4, 8):
        for n in range(4, 8):
            g = generate_torus_grid(m, n)
            if g:
                all_graphs.append(g)

    print("Total graphs to check: %d" % len(all_graphs))
    print("=" * 60)

    for i, g in enumerate(all_graphs):
        if (i + 1) % 50 == 0:
            print("Progress: %d/%d | n=%d" % (i+1, len(all_graphs), g.number_of_nodes()))

        is_ce, cycle = check_counterexample(g)
        if is_ce:
            print("[!!] POTENTIAL COUNTEREXAMPLE #%d: n=%d, m=%d" % (len(counterexamples)+1, g.number_of_nodes(), g.number_of_edges()))
            counterexamples.append(g)

    print("")
    print("=" * 60)
    print("RESULTS: Checked %d graphs, found %d candidates" % (len(all_graphs), len(counterexamples)))
    print("=" * 60)

    if counterexamples:
        print("")
        print("[!!] Potential counterexamples found!")
        for i, g in enumerate(counterexamples):
            print("  Candidate #%d: n=%d, m=%d" % (i+1, g.number_of_nodes(), g.number_of_edges()))
            nx.write_adjlist(g, "winner_005_candidate_%d.adjlist" % (i+1))
    else:
        print("[--] No counterexample found.")

if __name__ == "__main__":
    main()
