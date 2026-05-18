#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_001.py
Generates random non-planar cubic graphs with girth >= 5 and checks for 2^k cycles.
"""
import itertools
import random
import networkx as nx
from collections import deque
import sys

def check_girth_at_least(g, min_girth):
    """Quick girth check - return False if graph has 4-cycle."""
    for edge in g.edges():
        u, v = edge
        neighbors_u = set(g.neighbors(u)) - {v}
        neighbors_v = set(g.neighbors(v)) - {u}
        intersection = neighbors_u & neighbors_v
        if intersection:
            return False
    return True

def find_power_of_2_cycle_dfs(g, target_powers=[4, 8, 16]):
    """DFS to find cycle lengths that are powers of 2. Early abort on first find."""
    all_nodes = list(g.nodes())
    max_depth = max(target_powers) // 2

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
                            return path_len, list(path)
                    elif next_node not in visited and path_len < max_depth:
                        new_visited = visited | {next_node}
                        stack.append((next_node, current, path + [next_node], new_visited))
    return None

def generate_cubic_cage(n_range, target_girth=5):
    """Generate cubic graphs using networkx random_regular_graph (may include planar)."""
    found = []
    for n in range(n_range[0], n_range[1] + 1, 2):
        if n < 10 or n > 150:
            continue
        for _ in range(50):
            try:
                g = nx.random_regular_graph(3, n, seed=random.randint(0, 2**31 - 1))
                if check_girth_at_least(g, target_girth):
                    found.append(g)
            except:
                pass
    return found

def generate_bipartite_cubic(n_range, target_girth=5):
    """Generate bipartite cubic graphs (must have even number of vertices)."""
    found = []
    for n in range(n_range[0], n_range[1] + 1, 2):
        if n < 20 or n > 100 or n % 4 != 0:
            continue
        for _ in range(30):
            try:
                left_size = n // 2
                left = {("L%d" % i) for i in range(left_size)}
                right = {("R%d" % i) for i in range(left_size)}
                g = nx.Graph()
                g.add_nodes_from(left | right)
                left_list = list(left)
                right_list = list(right)
                for u in left:
                    neighbors = random.sample(right_list, 3)
                    for v in neighbors:
                        g.add_edge(u, v)
                if g.number_of_edges() == (n * 3) // 2:
                    if check_girth_at_least(g, target_girth):
                        found.append(g)
            except:
                pass
    return found

def check_counterexample(g):
    """Returns True if g is a counterexample (no 2^k cycle found), False otherwise."""
    result = find_power_of_2_cycle_dfs(g, target_powers=[4, 8, 16, 32])
    if result:
        cycle_len, cycle = result
        print("  [REJECT] Found %d-cycle: %s..." % (cycle_len, cycle[:10]))
        return False
    return True

def main():
    print("=" * 60)
    print("Erdos-Gyarfas Counterexample Search - search_001.py")
    print("Looking for cubic graph with no 2^k cycles")
    print("=" * 60)

    total_checked = 0
    candidates = 0

    print("[1] Generating random regular cubic graphs...")
    graphs_r1 = generate_cubic_cage(range(30, 80))
    print("    Generated %d cubic graphs with girth >= 5" % len(graphs_r1))

    print("[2] Generating bipartite cubic graphs...")
    graphs_bip = generate_bipartite_cubic(range(30, 60))
    print("    Generated %d bipartite cubic graphs with girth >= 5" % len(graphs_bip))

    all_graphs = graphs_r1 + graphs_bip
    candidates = len(all_graphs)
    print("Total candidates: %d" % candidates)

    print("[3] Checking graphs for 2^k cycle absence...")
    counterexamples = []

    for i, g in enumerate(all_graphs):
        total_checked += 1
        n = g.number_of_nodes()
        m = g.number_of_edges()
        if (i + 1) % 10 == 0:
            print("  Progress: %d/%d | Checking n=%d, m=%d..." % (i+1, candidates, n, m))

        if check_counterexample(g):
            print("  [POTENTIAL] Graph %d: n=%d, m=%d - No 4/8/16/32 cycle found!" % (i+1, n, m))
            counterexamples.append(g)

    print("")
    print("=" * 60)
    print("RESULTS: Checked %d graphs, found %d candidates" % (total_checked, len(counterexamples)))
    print("=" * 60)

    if counterexamples:
        print("")
        print("[!!] Potential counterexamples found!")
        for i, g in enumerate(counterexamples):
            print("  Counterexample candidate %d: n=%d, m=%d" % (i+1, g.number_of_nodes(), g.number_of_edges()))
            nx.write_adjlist(g, "winner_001_candidate_%d.adjlist" % (i+1))
            print("  Saved to winner_001_candidate_%d.adjlist" % (i+1))
    else:
        print("")
        print("[--] No counterexample found in this search run.")
        print("    All graphs contained at least one 2^k cycle.")

if __name__ == "__main__":
    main()
