#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_015.py
Large sample search with progress tracking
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
    print("Erdos-Gyarfas search_015 - Large sample search")
    print("=" * 50)

    counterexamples = []
    checked = 0
    total_valid = 0

    # Check 100 samples per size to find more no-4cycle graphs
    print("Random cubic (N=60-200, 100 samples each)...")
    for n in range(60, 202, 2):
        valid_count = 0
        for seed in range(100):
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if not is_strict_cubic(g) or has_4cycle(g):
                    continue
                valid_count += 1
                total_valid += 1
                cycle = check_power_of_2_cycles(g)
                checked += 1
                if cycle is None:
                    print("\n  [!!] n=%d seed=%d - COUNTEREXAMPLE!" % (n, seed))
                    counterexamples.append(g)
                    nx.write_adjlist(g, "winner_015_%d_%d.adjlist" % (n, seed))
            except:
                pass

        if time.time() - start > 600:
            print("  Timeout at N=%d" % n)
            break

        if valid_count > 0:
            print("  N=%d: %d/%d valid cubic, checked %d total" % (n, valid_count, 100, checked))

    print("")
    print("=" * 50)
    print("Total valid cubic graphs: %d" % total_valid)
    print("Checked: %d" % checked)
    print("Candidates: %d" % len(counterexamples))
    print("Time: %.1fs" % (time.time() - start))
    print("=" * 50)

    if counterexamples:
        print("\n[!!] COUNTEREXAMPLES FOUND!")
        for i, g in enumerate(counterexamples):
            n = g.number_of_nodes()
            print("  #%d: n=%d, m=%d, cubic=%s" % (i+1, n, g.number_of_edges(), is_strict_cubic(g)))

if __name__ == "__main__":
    main()
