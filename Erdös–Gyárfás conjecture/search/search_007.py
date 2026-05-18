#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_007.py
Fast cubic-only search (optimized for speed)
"""
import random
import networkx as nx

def check_power_of_2_cycles(g, max_check=64):
    target_powers = []
    p = 2
    while p <= max_check:
        target_powers.append(p)
        p *= 2

    max_depth = min(max(target_powers) // 2, 28)
    all_nodes = list(g.nodes())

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

def is_cubic_graph(g):
    if g.number_of_nodes() < 4:
        return False
    if g.number_of_nodes() % 2 != 0:
        return False
    expected_edges = (g.number_of_nodes() * 3) // 2
    if g.number_of_edges() != expected_edges:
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
    print("=" * 60)
    print("Erdos-Gyarfas Search - search_007.py")
    print("STRICT CUBIC ONLY - Fast search")
    print("=" * 60)

    counterexamples = []
    checked = 0

    for n in range(30, 100, 2):
        count = 100 if n < 60 else 50
        for seed in range(count):
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if not is_cubic_graph(g):
                    continue
                checked += 1

                if (checked % 200) == 0:
                    print("Checked: %d | n=%d" % (checked, n))

                if has_4cycle(g):
                    continue

                cycle = check_power_of_2_cycles(g)
                if cycle is None:
                    print("[!!] POTENTIAL COUNTEREXAMPLE: n=%d, m=%d" % (g.number_of_nodes(), g.number_of_edges()))
                    nx.write_adjlist(g, "winner_007_candidate_%d.adjlist" % (len(counterexamples)+1))
                    counterexamples.append(g)
            except:
                pass

    print("")
    print("=" * 60)
    print("RESULTS: Checked %d cubic graphs, found %d candidates" % (checked, len(counterexamples)))
    print("=" * 60)

if __name__ == "__main__":
    main()
