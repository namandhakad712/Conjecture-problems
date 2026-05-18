#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_013.py
Optimized large cubic search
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
    start_time = time.time()
    print("Erdos-Gyarfas search_013")
    print("Optimized large cubic search")
    print("=" * 50)

    counterexamples = []
    checked = 0

    print("Random cubic NO-4cycle (N=100-160, 20 samples)...")
    for n in range(100, 162, 2):
        count = 0
        for seed in range(20):
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if not is_strict_cubic(g) or has_4cycle(g):
                    continue
                count += 1
                cycle = check_power_of_2_cycles(g)
                checked += 1
                if cycle is None:
                    print("  [!!] COUNTEREXAMPLE: n=%d seed=%d" % (n, seed))
                    counterexamples.append(g)
            except:
                pass
        if count > 0:
            print("  N=%d: %d checked" % (n, count))
        if time.time() - start_time > 300:
            print("  Timeout")
            break

    print("=" * 50)
    elapsed = time.time() - start_time
    print("RESULTS: %d checked, %d candidates (%.1fs)" % (checked, len(counterexamples), elapsed))

    if counterexamples:
        for i, g in enumerate(counterexamples):
            print("  #%d: n=%d" % (i+1, g.number_of_nodes()))

if __name__ == "__main__":
    main()
