#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_009.py
Minimal fast search
"""
import networkx as nx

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

def main():
    print("Erdos-Gyarfas search_009")
    print("=" * 40)
    counterexamples = []
    checked = 0

    print("Dihedral Cayley (N=8-30)...")
    for n in range(8, 32, 2):
        g = nx.Graph()
        for i in range(n):
            g.add_node(("r", i))
            g.add_node(("f", i))
        for i in range(n):
            g.add_edge(("r", i), ("r", (i + 1) % n))
            g.add_edge(("r", i), ("f", i))
            g.add_edge(("f", i), ("r", (i + 1) % n))
            g.add_edge(("f", i), ("f", (i - 1) % n))
            g.add_edge(("f", i), ("f", (i + 1) % n))

        cycle = check_power_of_2_cycles(g)
        checked += 1
        if cycle is None:
            print("  [!!] COUNTEREXAMPLE: Dihedral n=%d" % n)
            counterexamples.append(g)

    print("Random cubic (N=30-50, 20 samples)...")
    for n in range(30, 52, 2):
        for seed in range(20):
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if g.number_of_nodes() % 2 != 0 or g.number_of_edges() != (n * 3) // 2:
                    continue
                if g.number_of_nodes() != n:
                    continue
                cycle = check_power_of_2_cycles(g)
                checked += 1
                if cycle is None:
                    print("  [!!] COUNTEREXAMPLE: Random n=%d seed=%d" % (n, seed))
                    counterexamples.append(g)
            except:
                pass

    print("=" * 40)
    print("RESULTS: %d checked, %d candidates" % (checked, len(counterexamples)))

if __name__ == "__main__":
    main()
