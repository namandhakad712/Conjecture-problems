#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Verify candidates from search_006.py
"""
import networkx as nx

def check_all_cubic(g):
    """Check if all vertices have degree 3."""
    for node in g.nodes():
        if g.degree(node) != 3:
            return False, g.degree(node)
    return True, None

def check_power_of_2_cycles(g, max_check=128):
    """DFS check for any cycle length that is a power of 2."""
    target_powers = []
    p = 2
    while p <= max_check:
        target_powers.append(p)
        p *= 2

    all_nodes = list(g.nodes())
    max_depth = min(max(target_powers) // 2, 60)

    found_cycles = []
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
                            found_cycles.append(path_len)
                    elif next_node not in visited and path_len < max_depth:
                        stack.append((next_node, current, path + [next_node], visited | {next_node}))
    return found_cycles

candidates = [
    ("winner_006_candidate_1.adjlist", 55, 60),
    ("winner_006_candidate_2.adjlist", 77, 84),
    ("winner_006_candidate_3.adjlist", 5, 5),
]

print("=" * 60)
print("Candidate Verification")
print("=" * 60)

for fname, expected_n, expected_m in candidates:
    try:
        g = nx.read_adjlist(fname)
        print("\n%s" % fname)
        print("  Nodes: %d (expected %d)" % (g.number_of_nodes(), expected_n))
        print("  Edges: %d (expected %d)" % (g.number_of_edges(), expected_m))

        is_cubic, bad_deg = check_all_cubic(g)
        print("  Cubic (all deg=3): %s" % is_cubic)
        if not is_cubic:
            print("  WARNING: Node with degree %d found" % bad_deg)

        cycles = check_power_of_2_cycles(g)
        if cycles:
            print("  2^k cycles found: %s" % sorted(set(cycles)))
        else:
            print("  NO 2^k cycles found - CONFIRMED COUNTEREXAMPLE!")

    except Exception as e:
        print("\n%s - ERROR: %s" % (fname, e))

print("\n" + "=" * 60)
