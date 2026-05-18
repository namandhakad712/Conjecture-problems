#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_010.py
Larger random cubic graphs (N=50-150)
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

def main():
    start_time = time.time()
    print("Erdos-Gyarfas search_010")
    print("Larger random cubic graphs")
    print("=" * 50)

    counterexamples = []
    checked = 0
    timeout_seconds = 300
    max_check = 500

    print("Random cubic N=50-100 (30 samples each)...")
    for n in range(50, 102, 2):
        for seed in range(30):
            if time.time() - start_time > timeout_seconds:
                print("  Timeout reached")
                break
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if not is_cubic(g) or has_4cycle(g):
                    continue
                cycle = check_power_of_2_cycles(g)
                checked += 1
                if cycle is None:
                    print("  [!!] COUNTEREXAMPLE: n=%d seed=%d" % (n, seed))
                    counterexamples.append(g)
                    nx.write_adjlist(g, "winner_010_candidate_%d.adjlist" % len(counterexamples))
            except:
                pass
        if time.time() - start_time > timeout_seconds:
            break

    print("=" * 50)
    elapsed = time.time() - start_time
    print("RESULTS: %d checked, %d candidates (%.1f sec)" % (checked, len(counterexamples), elapsed))
    print("=" * 50)

if __name__ == "__main__":
    main()
