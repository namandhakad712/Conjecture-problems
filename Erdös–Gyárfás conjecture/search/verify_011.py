#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Verify candidates from search_011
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

def verify_search():
    print("Re-running search_011 to verify candidates...")
    import time

    checked = 0
    counterexamples = []

    print("[1] Subdivisions of Petersen/Heawood...")
    bases = [nx.petersen_graph(), nx.heawood_graph()]
    for base in bases:
        for iters in range(1, 4):
            g = base.copy()
            for _ in range(iters):
                edges = list(g.edges())
                new_edges = []
                for u, v in edges:
                    w = g.number_of_nodes()
                    g.add_node(w)
                    new_edges.append((u, w))
                    new_edges.append((w, v))
                g.remove_edges_from(edges)
                g.add_edges_from(new_edges)

            is_c = is_cubic(g)
            cycle = check_power_of_2_cycles(g)
            checked += 1
            print("  %s subdivision %d: cubic=%s cycle=%s n=%d m=%d" % (
                base.name, iters, is_c, cycle, g.number_of_nodes(), g.number_of_edges()))
            if cycle is None:
                if is_c:
                    print("  [!!] COUNTEREXAMPLE!")
                else:
                    print("  NOT CUBIC - ignoring")
                counterexamples.append(g)

    print("[2] Large random cubic N=100-200...")
    for n in range(100, 202, 10):
        for seed in range(10):
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if not is_cubic(g):
                    continue
                cycle = check_power_of_2_cycles(g)
                checked += 1
                if cycle is None:
                    print("  [!!] COUNTEREXAMPLE: n=%d seed=%d" % (n, seed))
                    if is_cubic(g):
                        counterexamples.append(g)
            except:
                pass

    print("")
    print("RESULTS: %d checked, %d cubic candidates" % (checked, len([g for g in counterexamples if is_cubic(g)])))

if __name__ == "__main__":
    verify_search()
