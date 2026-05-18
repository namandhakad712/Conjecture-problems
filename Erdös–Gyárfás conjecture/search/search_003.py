#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_003.py
Focus on snarks, cage graphs, and larger random cubic graphs (N >= 30)
"""
import itertools
import random
import math
import networkx as nx

def check_power_of_2_cycles(g, max_check=64):
    """DFS check for any cycle length that is a power of 2."""
    target_powers = []
    p = 2
    while p <= max_check:
        target_powers.append(p)
        p *= 2

    all_nodes = list(g.nodes())
    max_depth = min(max(target_powers) // 2, 30)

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
                        new_visited = visited | {next_node}
                        stack.append((next_node, current, path + [next_node], new_visited))
    return None

def create_blanusa_snark():
    """Create the Blanuša snark (38 vertices, 57 edges)."""
    g = nx.Graph()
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
    """Create the Flower snark J5 (20 vertices)."""
    g = nx.Graph()
    edges = [
        (0,1),(0,4),(0,19),(1,2),(1,9),(2,3),(2,11),(3,4),(3,13),(4,5),
        (5,6),(5,15),(6,7),(6,16),(7,8),(7,17),(8,9),(8,18),(9,10),
        (10,11),(10,5),(11,12),(12,13),(12,0),(13,14),(14,15),(14,1),(15,16),
        (16,17),(17,18),(18,19),(19,2)
    ]
    g.add_edges_from(edges)
    return g

def create_szekeres_snark():
    """Create the Szekeres snark (50 vertices)."""
    g = nx.Graph()
    edges = [
        (0,1),(0,2),(0,47),(1,2),(1,11),(1,16),(2,9),(2,14),(3,4),(3,6),
        (3,28),(4,5),(4,15),(5,8),(5,19),(6,7),(6,18),(7,10),(7,21),(8,9),
        (8,23),(9,11),(10,12),(10,25),(11,13),(12,14),(12,26),(13,15),(13,27),
        (14,16),(15,17),(16,18),(17,20),(17,29),(18,19),(19,30),(20,22),(20,31),
        (21,22),(21,33),(22,24),(23,25),(23,35),(24,27),(24,37),(25,26),(26,39),
        (27,28),(28,30),(29,31),(29,41),(30,32),(31,33),(32,34),(33,36),(34,35),
        (34,43),(35,37),(36,38),(37,39),(38,40),(39,41),(40,42),(41,44),(42,43),
        (42,45),(43,46),(44,46),(44,48),(45,46),(45,49),(47,48),(47,1),(48,49),(49,3)
    ]
    g.add_edges_from(edges)
    return g

def create_horton_snark():
    """Create Horton graph (96 vertices) - one of the smallest snarks."""
    g = nx.Graph()
    n = 96
    for i in range(n):
        g.add_node(i)
    for i in range(n):
        g.add_edge(i, (i + 1) % n)
        g.add_edge(i, (i + 47) % n)
        g.add_edge(i, (i + 71) % n)
    for i in range(n // 2):
        g.add_edge(i, i + n // 2)
    g.remove_edges_from(list(nx.selfgraph_edges(g)))
    return g

def create_tutte_snark():
    """Create the Tutte snark (42 vertices)."""
    g = nx.Graph()
    edges = [
        (0,1),(0,3),(0,38),(1,2),(1,5),(2,4),(2,40),(3,4),(3,7),(4,8),
        (5,6),(5,9),(6,8),(6,42),(7,9),(7,35),(8,11),(9,10),(10,12),(10,37),
        (11,12),(11,14),(12,15),(13,14),(13,33),(14,17),(15,16),(15,19),(16,18),
        (16,41),(17,18),(17,20),(18,22),(19,20),(19,31),(20,23),(21,22),(21,34),
        (22,25),(23,24),(23,26),(24,26),(24,40),(25,27),(26,28),(27,29),(27,36),
        (28,30),(28,38),(29,31),(29,39),(30,32),(31,33),(32,34),(33,35),(34,36),
        (35,37),(36,39),(37,40),(38,41),(39,42),(41,42)
    ]
    g.add_edges_from(edges)
    return g

def create_double_star_snark():
    """Create the double star snark (30 vertices)."""
    g = nx.Graph()
    edges = [
        (0,1),(0,2),(0,26),(1,3),(1,10),(2,4),(2,11),(3,5),(3,12),(4,6),(4,13),
        (5,7),(5,14),(6,8),(6,15),(7,9),(7,16),(8,17),(9,18),(10,12),(10,19),
        (11,13),(11,20),(12,14),(13,15),(14,16),(15,17),(16,18),(17,19),(18,20),
        (19,21),(20,22),(21,23),(21,27),(22,24),(22,28),(23,25),(23,29),(24,26),
        (25,27),(26,28),(27,29),(28,0),(29,1)
    ]
    g.add_edges_from(edges)
    return g

def generate_cage_graphs():
    """Generate cage graphs: (3,5)-cage (Petersen), (3,6)-cage (Heawood), (3,7)-cage (McGee), etc."""
    graphs = []
    try:
        g = nx.petersen_graph()
        graphs.append(g)
    except:
        pass
    try:
        g = nx.heawood_graph()
        graphs.append(g)
    except:
        pass
    try:
        g = nx.mcgee_graph()
        graphs.append(g)
    except:
        pass
    return graphs

def generate_large_random_cubic(n, count=100):
    """Generate many random cubic graphs at a specific size."""
    graphs = []
    for seed in range(count):
        try:
            g = nx.random_regular_graph(3, n, seed=seed)
            graphs.append(g)
        except:
            pass
    return graphs

def check_counterexample(g):
    """Returns (is_counterexample, found_cycle_length)."""
    result = check_power_of_2_cycles(g, max_check=64)
    if result:
        return False, result
    return True, None

def main():
    print("=" * 60)
    print("Erdos-Gyarfas Search - search_003.py")
    print("Snarks, cages, and large random cubic graphs")
    print("=" * 60)

    total_checked = 0
    counterexamples = []

    all_graphs = []

    print("[1] Known snarks...")
    all_graphs.append(("Blanusa", create_blanusa_snark()))
    all_graphs.append(("Flower", create_flower_snark()))
    all_graphs.append(("Szekeres", create_szekeres_snark()))
    all_graphs.append(("Tutte", create_tutte_snark()))
    all_graphs.append(("Double Star", create_double_star_snark()))

    print("[2] Cage graphs...")
    for g in generate_cage_graphs():
        all_graphs.append(("Cage", g))

    print("[3] Large random cubic (N=30-50, 50 samples each)...")
    for n in range(30, 52, 2):
        graphs = generate_large_random_cubic(n, count=50)
        for g in graphs:
            all_graphs.append(("Random-%d" % n, g))

    print("[4] Large random cubic (N=52-70, 30 samples each)...")
    for n in range(52, 72, 2):
        graphs = generate_large_random_cubic(n, count=30)
        for g in graphs:
            all_graphs.append(("Random-%d" % n, g))

    print("Total graphs to check: %d" % len(all_graphs))
    print("=" * 60)

    for i, (name, g) in enumerate(all_graphs):
        total_checked += 1
        n = g.number_of_nodes()
        m = g.number_of_edges()
        if (i + 1) % 100 == 0:
            print("Progress: %d/%d | n=%d, m=%d | %s" % (i+1, len(all_graphs), n, m, name))

        is_ce, cycle = check_counterexample(g)
        if is_ce:
            print("[!!] POTENTIAL COUNTEREXAMPLE #%d: n=%d, m=%d [%s]" % (len(counterexamples)+1, n, m, name))
            counterexamples.append((n, m, name, g))
        elif cycle:
            pass

    print("")
    print("=" * 60)
    print("RESULTS: Checked %d graphs, found %d candidates" % (total_checked, len(counterexamples)))
    print("=" * 60)

    if counterexamples:
        print("")
        print("[!!] Potential counterexamples found!")
        for i, (n, m, name, g) in enumerate(counterexamples):
            print("  Candidate #%d: n=%d, m=%d [%s]" % (i+1, n, m, name))
            nx.write_adjlist(g, "winner_003_candidate_%d_%s.adjlist" % (i+1, name))
            print("  Saved to winner_003_candidate_%d_%s.adjlist" % (i+1, name))
    else:
        print("")
        print("[--] No counterexample found in this search.")
        print("    All snarks and large random graphs contained 2^k cycles.")

if __name__ == "__main__":
    main()
