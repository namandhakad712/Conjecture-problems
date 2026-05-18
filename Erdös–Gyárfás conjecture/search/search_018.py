#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_018.py
Massive search with multiple strategies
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
    print("Erdos-Gyarfas search_018 - Massive search")
    print("=" * 60)

    counterexamples = []
    checked = 0

    # Strategy 1: Huge sample at each size (no 4-cycle)
    print("\n[1] Massive random cubic NO-4cycle (N=100-800, 200 samples)...")
    for n in range(100, 802, 50):
        if time.time() - start > 1800:
            print("  Timeout at N=%d" % n)
            break
        count = 0
        for seed in range(200):
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if not is_strict_cubic(g) or has_4cycle(g):
                    continue
                count += 1
                cycle = check_power_of_2_cycles(g)
                checked += 1
                if cycle is None:
                    print("\n  [!!] COUNTEREXAMPLE: n=%d seed=%d" % (n, seed))
                    counterexamples.append(g)
                    nx.write_adjlist(g, "winner_018_%d_%d.adjlist" % (n, seed))
            except:
                pass
        print("  N=%d: %d cubic graphs checked" % (n, count))

    # Strategy 2: Regular graph with different degree sequences
    print("\n[2] 3-regular graphs from different seeds (N=100-500)...")
    for n in range(100, 502, 100):
        if time.time() - start > 2400:
            print("  Timeout")
            break
        for seed in range(100):
            try:
                g = nx.random_regular_graph(3, n, seed=seed+10000)
                if is_strict_cubic(g):
                    cycle = check_power_of_2_cycles(g)
                    checked += 1
                    if cycle is None:
                        print("\n  [!!] COUNTEREXAMPLE: n=%d seed=%d" % (n, seed+10000))
                        counterexamples.append(g)
                        nx.write_adjlist(g, "winner_018_reg_%d_%d.adjlist" % (n, seed))
            except:
                pass

    # Strategy 3: Connected cubic graphs only
    print("\n[3] Connected 3-regular graphs (N=50-300)...")
    for n in range(50, 302, 25):
        if time.time() - start > 3000:
            print("  Timeout")
            break
        for seed in range(50):
            try:
                g = nx.random_regular_graph(3, n, seed=seed+20000)
                if is_strict_cubic(g) and nx.is_connected(g):
                    cycle = check_power_of_2_cycles(g)
                    checked += 1
                    if cycle is None:
                        print("\n  [!!] COUNTEREXAMPLE: n=%d seed=%d" % (n, seed+20000))
                        counterexamples.append(g)
                        nx.write_adjlist(g, "winner_018_conn_%d_%d.adjlist" % (n, seed))
            except:
                pass

    print("")
    print("=" * 60)
    print("RESULTS: Checked %d, Candidates: %d, Time: %.1fs" % (checked, len(counterexamples), time.time()-start))
    print("=" * 60)

    if counterexamples:
        print("\n[!!!] COUNTEREXAMPLES FOUND [!!!]")
        for i, g in enumerate(counterexamples):
            print("  #%d: n=%d" % (i+1, g.number_of_nodes()))

if __name__ == "__main__":
    main()