#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_017.py
Ultra-large cubic search (N=500-1000)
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

def main():
    start = time.time()
    print("Erdos-Gyarfas search_017 - Ultra-large cubic")
    print("=" * 50)

    counterexamples = []
    checked = 0

    print("Random cubic (N=500-1000, 20 samples each)...")
    for n in range(500, 1002, 20):
        if time.time() - start > 1200:
            print("  Timeout at N=%d" % n)
            break
        for seed in range(20):
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if not is_strict_cubic(g):
                    continue
                cycle = check_power_of_2_cycles(g)
                checked += 1
                if cycle is None:
                    print("\n  [!!] COUNTEREXAMPLE: n=%d seed=%d" % (n, seed))
                    counterexamples.append(g)
                    nx.write_adjlist(g, "winner_017_%d_%d.adjlist" % (n, seed))
            except:
                pass
        print("  N=%d done" % n)

    print("=" * 50)
    print("Checked: %d, Candidates: %d, Time: %.1fs" % (checked, len(counterexamples), time.time()-start))

    if counterexamples:
        for i, g in enumerate(counterexamples):
            print("  #%d: n=%d" % (i+1, g.number_of_nodes()))

if __name__ == "__main__":
    main()