#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_014.py
Comprehensive final search with many graph families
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
                    if next_node not in visited and len(path) < 28:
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

def create_petersen_variant():
    """Create a modified Petersen graph."""
    g = nx.petersen_graph()
    return g

def generate_many_snarks():
    """Generate various snark constructions."""
    snarks = []

    # Blanusa (38)
    g = nx.Graph()
    edges = [(0,1),(0,2),(0,34),(0,35),(1,2),(1,11),(1,14),(2,7),(2,10),
             (3,4),(3,6),(3,26),(4,5),(4,13),(5,8),(5,15),(6,9),(6,12),
             (7,8),(7,21),(8,19),(9,10),(9,23),(10,22),(11,12),(11,15),(12,14),
             (13,14),(13,29),(14,31),(15,32),(16,17),(16,19),(16,25),(17,18),(17,21),
             (18,20),(18,33),(19,20),(20,22),(20,35),(21,23),(22,24),(23,25),(24,26),
             (24,33),(25,27),(26,28),(27,28),(27,37),(28,29),(29,30),(30,31),(30,36),
             (31,33),(32,34),(32,36),(33,34),(35,37),(36,37)]
    g.add_edges_from(edges)
    if is_strict_cubic(g):
        snarks.append(g)

    # Flower (20)
    g = nx.Graph()
    edges = [(0,1),(0,4),(0,19),(1,2),(1,9),(2,3),(2,11),(3,4),(3,13),(4,5),
             (5,6),(5,15),(6,7),(6,16),(7,8),(7,17),(8,9),(8,18),(9,10),
             (10,11),(10,5),(11,12),(12,13),(12,0),(13,14),(14,15),(14,1),(15,16),
             (16,17),(17,18),(18,19),(19,2)]
    g.add_edges_from(edges)
    if is_strict_cubic(g):
        snarks.append(g)

    return snarks

def main():
    start_time = time.time()
    print("=" * 60)
    print("Erdos-Gyarfas Search - search_014.py")
    print("Comprehensive final search")
    print("=" * 60)

    counterexamples = []
    checked = 0

    # Known snarks
    print("\n[1] Known snarks...")
    snarks = generate_many_snarks()
    for i, g in enumerate(snarks):
        cycle = check_power_of_2_cycles(g)
        checked += 1
        print("  Snark #%d: n=%d, cycle=%s" % (i+1, g.number_of_nodes(), cycle))
        if cycle is None:
            print("  [!!] COUNTEREXAMPLE!")
            counterexamples.append(g)

    # NetworkX graphs
    print("\n[2] NetworkX cubic graphs...")
    for name in ["petersen_graph", "heawood_graph", "frucht_graph", "desargues_graph"]:
        try:
            g = getattr(nx, name)()
            if is_strict_cubic(g):
                cycle = check_power_of_2_cycles(g)
                checked += 1
                print("  %s: n=%d, cycle=%s" % (name, g.number_of_nodes(), cycle))
                if cycle is None:
                    print("  [!!] COUNTEREXAMPLE!")
                    counterexamples.append(g)
        except:
            pass

    # Random cubic (larger samples)
    print("\n[3] Random cubic (N=50-150, 50 samples each)...")
    for n in range(50, 152, 2):
        count = 0
        for seed in range(50):
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if not is_strict_cubic(g):
                    continue
                if has_4cycle(g):
                    continue
                count += 1
                cycle = check_power_of_2_cycles(g)
                checked += 1
                if cycle is None:
                    print("  [!!] COUNTEREXAMPLE: n=%d seed=%d" % (n, seed))
                    counterexamples.append(g)
            except:
                pass
        if time.time() - start_time > 600:
            print("  Timeout at N=%d" % n)
            break

    print("")
    print("=" * 60)
    elapsed = time.time() - start_time
    print("RESULTS: %d checked, %d candidates (%.1fs)" % (checked, len(counterexamples), elapsed))
    print("=" * 60)

    if counterexamples:
        print("\n[!!] COUNTEREXAMPLES FOUND!")
        for i, g in enumerate(counterexamples):
            print("  #%d: n=%d, cubic=%s" % (i+1, g.number_of_nodes(), is_strict_cubic(g)))
            nx.write_adjlist(g, "winner_014_%d.adjlist" % (i+1))

if __name__ == "__main__":
    main()
