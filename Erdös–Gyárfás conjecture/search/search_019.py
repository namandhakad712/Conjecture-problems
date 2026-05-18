#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_019.py
Extremely large search + specific constructions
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

def create_dense_cubic():
    """Create dense cubic graphs by adding edges carefully."""
    graphs = []
    # Create a cycle base and add chords
    for n in [100, 200, 300, 400]:
        g = nx.cycle_graph(n)
        # Add edges to make it cubic
        for i in range(n):
            if g.degree(i) < 3:
                g.add_edge(i, (i + n//2) % n)
        for i in range(n):
            if g.degree(i) < 3:
                g.add_edge(i, (i + n//3) % n)
        for i in range(n):
            if g.degree(i) < 3:
                g.add_edge(i, (i + n//4) % n)
        if is_strict_cubic(g):
            graphs.append(g)
    return graphs

def create_barbell_graph():
    """Create barbell-like cubic graphs."""
    graphs = []
    for n in [50, 100, 150, 200]:
        # Two cycles connected by bridges
        g = nx.Graph()
        for i in range(n):
            g.add_edge(i, (i+1) % n)
            g.add_edge(n+i, (n+i+1) % n)
        # Add connections
        for i in range(3):
            g.add_edge(i, n+i)
            g.add_edge(n-1-i, n+n-1-i)
        # Fill to cubic
        for i in range(2*n):
            while g.degree(i) < 3:
                g.add_edge(i, (i + 7) % (2*n))
        if is_strict_cubic(g):
            graphs.append(g)
    return graphs

def main():
    start = time.time()
    print("Erdos-Gyarfas search_019 - Extreme search")
    print("=" * 60)

    counterexamples = []
    checked = 0

    # Strategy 1: Massive sample NO-4cycle
    print("\n[1] Extreme random NO-4cycle (N=200-1000, 100 samples)...")
    for n in range(200, 1002, 50):
        if time.time() - start > 1200:
            print("  Timeout")
            break
        count = 0
        for seed in range(100):
            try:
                g = nx.random_regular_graph(3, n, seed=seed+50000)
                if not is_strict_cubic(g) or has_4cycle(g):
                    continue
                count += 1
                cycle = check_power_of_2_cycles(g)
                checked += 1
                if cycle is None:
                    print("\n  [!!] COUNTEREXAMPLE: n=%d seed=%d" % (n, seed+50000))
                    counterexamples.append(g)
                    nx.write_adjlist(g, "winner_019_%d_%d.adjlist" % (n, seed))
            except:
                pass
        print("  N=%d: %d checked" % (n, count))

    # Strategy 2: Dense cubic constructions
    print("\n[2] Dense cubic constructions...")
    for g in create_dense_cubic():
        cycle = check_power_of_2_cycles(g)
        checked += 1
        if cycle is None:
            print("  [!!] Dense: n=%d" % g.number_of_nodes())
            counterexamples.append(g)

    # Strategy 3: Barbell constructions
    print("\n[3] Barbell constructions...")
    for g in create_barbell_graph():
        cycle = check_power_of_2_cycles(g)
        checked += 1
        if cycle is None:
            print("  [!!] Barbell: n=%d" % g.number_of_nodes())
            counterexamples.append(g)

    # Strategy 4: More connected-only graphs
    print("\n[4] Connected cubic (N=100-1000)...")
    for n in range(100, 1002, 100):
        if time.time() - start > 1800:
            print("  Timeout")
            break
        for seed in range(30):
            try:
                g = nx.random_regular_graph(3, n, seed=seed+80000)
                if is_strict_cubic(g) and nx.is_connected(g):
                    cycle = check_power_of_2_cycles(g)
                    checked += 1
                    if cycle is None:
                        print("\n  [!!] Connected: n=%d seed=%d" % (n, seed+80000))
                        counterexamples.append(g)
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