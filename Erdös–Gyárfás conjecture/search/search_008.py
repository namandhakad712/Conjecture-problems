#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_008.py
Quick check of known snarks
"""
import networkx as nx

def check_power_of_2_cycles(g):
    target_powers = [4, 8, 16, 32, 64]
    max_depth = 28
    all_nodes = list(g.nodes())

    for start in all_nodes:
        for neighbor in g.neighbors(start):
            stack = [(neighbor, start, [start, neighbor], {neighbor})]
            while stack:
                current, parent, path, visited = stack.pop()
                for next_node in g.neighbors(current):
                    if next_node == parent:
                        continue
                    path_len = len(path)
                    if next_node == start:
                        if path_len in target_powers:
                            return path_len
                    elif next_node not in visited and path_len < max_depth:
                        stack.append((next_node, current, path + [next_node], visited | {next_node}))
    return None

def create_blanusa_snark():
    g = nx.Graph()
    edges = [(i, j) for i in range(38) for j in range(i+1, 38) if False]
    edges = [
        (0,1),(0,2),(0,34),(0,35),(1,2),(1,11),(1,14),(2,7),(2,10),
        (3,4),(3,6),(3,26),(4,5),(4,13),(5,8),(5,15),(6,9),(6,12),
        (7,8),(7,21),(8,19),(9,10),(9,23),(10,22),(11,12),(11,15),(12,14),
        (13,14),(13,29),(14,31),(15,32),(16,17),(16,19),(16,25),(17,18),(17,21),
        (18,20),(18,33),(19,20),(20,22),(20,35),(21,23),(22,24),(23,25),(24,26),
        (24,33),(25,27),(26,28),(27,28),(27,37),(28,29),(29,30),(30,31),(30,36),
        (31,33),(32,34),(32,36),(33,34),(35,37),(36,37)
    ]
    g.add_edges_from(edges)
    return g

def create_flower_snark():
    g = nx.Graph()
    edges = [
        (0,1),(0,4),(0,19),(1,2),(1,9),(2,3),(2,11),(3,4),(3,13),(4,5),
        (5,6),(5,15),(6,7),(6,16),(7,8),(7,17),(8,9),(8,18),(9,10),
        (10,11),(10,5),(11,12),(12,13),(12,0),(13,14),(14,15),(14,1),(15,16),
        (16,17),(17,18),(18,19),(19,2)
    ]
    g.add_edges_from(edges)
    return g

def main():
    print("Erdos-Gyarfas Search - search_008.py")
    print("Checking known snarks...")
    print("=" * 40)

    snarks = [
        ("Petersen", nx.petersen_graph()),
        ("Heawood", nx.heawood_graph()),
        ("Frucht", nx.frucht_graph()),
    ]

    snarks.append(("Blanusa", create_blanusa_snark()))
    snarks.append(("Flower", create_flower_snark()))

    for name, g in snarks:
        print("Checking %s (n=%d)..." % (name, g.number_of_nodes()))
        cycle = check_power_of_2_cycles(g)
        if cycle:
            print("  Rejected: found %d-cycle" % cycle)
        else:
            print("  [!!] POTENTIAL COUNTEREXAMPLE!")

if __name__ == "__main__":
    main()
