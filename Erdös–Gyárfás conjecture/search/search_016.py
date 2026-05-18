#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_016.py
Very large cubic search (N=200-500)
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
    print("Erdos-Gyarfas search_016 - Very large cubic")
    print("=" * 50)

    counterexamples = []
    checked = 0
    total_valid = 0

    print("Random cubic (N=200-500, 50 samples each)...")
    for n in range(200, 502, 10):
        if time.time() - start > 600:
            print("  Timeout at N=%d" % n)
            break
        valid_count = 0
        for seed in range(50):
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if not is_strict_cubic(g):
                    continue
                valid_count += 1
                total_valid += 1
                cycle = check_power_of_2_cycles(g)
                checked += 1
                if cycle is None:
                    print("\n  [!!] n=%d seed=%d - COUNTEREXAMPLE!" % (n, seed))
                    counterexamples.append(g)
                    nx.write_adjlist(g, "winner_016_%d_%d.adjlist" % (n, seed))
            except:
                pass

        if valid_count > 0:
            print("  N=%d: %d valid cubic checked" % (n, valid_count))

    print("")
    print("=" * 50)
    print("Total valid: %d, Checked: %d, Candidates: %d" % (total_valid, checked, len(counterexamples)))
    print("Time: %.1fs" % (time.time() - start))
    print("=" * 50)

    if counterexamples:
        for i, g in enumerate(counterexamples):
            print("  #%d: n=%d" % (i+1, g.number_of_nodes()))

if __name__ == "__main__":
    main()
