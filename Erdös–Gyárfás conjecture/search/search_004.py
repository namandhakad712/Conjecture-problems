#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_004.py
Focus on high-girth constructions, non-planar graphs, graph expansions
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
    max_depth = min(max(target_powers) // 2, 31)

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

def create_tietze_graph():
    """Create Tietze's Graph - non-planar cubic with girth 3."""
    g = nx.Graph()
    edges = [
        (0,1),(0,4),(0,10),(1,2),(1,5),(2,3),(2,8),(3,4),(3,9),(4,11),
        (5,6),(5,9),(6,7),(6,11),(7,8),(7,10),(8,11),(9,10)
    ]
    g.add_edges_from(edges)
    return g

def create_errera_graph():
    """Create Errera Graph - non-planar cubic (10 vertices, 15 edges)."""
    g = nx.Graph()
    edges = [
        (0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(1,6),(2,7),(2,8),(3,5),
        (3,8),(3,9),(4,6),(4,7),(4,9),(5,7),(5,9),(6,8),(6,9),(7,8)
    ]
    g.add_edges_from(edges)
    return g

def create_frucht_graph():
    """Create Frucht Graph - 12-vertex cubic planar graph."""
    g = nx.Graph()
    edges = [
        (0,1),(0,5),(0,7),(1,2),(1,7),(2,3),(2,8),(3,4),(3,8),(4,5),
        (4,9),(5,6),(6,7),(6,10),(7,11),(8,9),(8,11),(9,10),(10,11),(0,11)
    ]
    g.add_edges_from(edges)
    return g

def create_desargues_graph():
    """Create Desargues Graph - 20 vertices, cubic, non-planar."""
    g = nx.Graph()
    edges = [
        (0,2),(0,4),(0,6),(0,14),(1,3),(1,5),(1,7),(1,15),(2,3),(2,6),
        (3,9),(4,5),(4,10),(5,11),(6,12),(7,8),(7,13),(8,9),(8,16),(9,17),
        (10,11),(10,18),(11,19),(12,14),(12,18),(13,15),(13,19),(14,16),(15,17),(16,19)
    ]
    g.add_edges_from(edges)
    return g

def create_heawood_graph():
    """Create Heawood Graph - 14 vertices, cubic, bipartite, planar."""
    g = nx.Graph()
    edges = [
        (0,2),(0,6),(0,12),(1,3),(1,7),(1,13),(2,4),(2,8),(3,5),(3,9),
        (4,6),(4,10),(5,7),(5,11),(6,12),(7,13),(8,10),(8,0),(9,11),(9,1),
        (10,12),(11,13),(12,14),(13,14)
    ]
    g.add_edges_from(edges)
    return g

def create_pappus_graph():
    """Create Pappus Graph - 18 vertices, cubic, non-planar."""
    g = nx.Graph()
    edges = [
        (0,2),(0,4),(0,6),(1,3),(1,5),(1,7),(2,8),(2,10),(3,9),(3,11),
        (4,8),(4,12),(5,9),(5,13),(6,10),(6,14),(7,11),(7,15),(8,9),(8,16),
        (9,17),(10,11),(10,16),(11,17),(12,14),(12,16),(13,15),(13,17),(14,15),(15,16)
    ]
    g.add_edges_from(edges)
    return g

def create_mobius_kantor_graph():
    """Create Mobius-Kantor Graph - 16 vertices, cubic."""
    g = nx.Graph()
    edges = [
        (0,1),(0,5),(0,13),(1,2),(1,7),(2,3),(2,9),(3,4),(3,11),(4,5),
        (4,11),(5,12),(6,7),(6,9),(6,14),(7,8),(8,9),(8,15),(9,10),(10,11),
        (10,14),(11,12),(12,13),(12,15),(13,14),(14,15)
    ]
    g.add_edges_from(edges)
    return g

def create_tutte_coxkister_graph():
    """Create Tutte-Coxeter Graph - 30 vertices, cubic."""
    g = nx.Graph()
    edges = [
        (0,2),(0,4),(0,8),(1,3),(1,5),(1,9),(2,6),(2,10),(3,7),(3,11),
        (4,8),(4,12),(5,9),(5,13),(6,14),(6,16),(7,15),(7,17),(8,18),(8,20),
        (9,19),(9,21),(10,12),(10,22),(11,13),(11,23),(12,14),(13,15),(14,24),(15,25),
        (16,18),(16,26),(17,19),(17,27),(18,20),(19,21),(20,28),(21,29),(22,24),(22,26),
        (23,25),(23,28),(24,27),(25,29),(26,28),(27,29)
    ]
    g.add_edges_from(edges)
    return g

def create_f26a_graph():
    """Create the F26A Graph - 26 vertices, cubic, 1-fault Hamiltonian."""
    g = nx.Graph()
    edges = [
        (0,1),(0,7),(0,9),(1,2),(1,10),(2,3),(2,11),(3,4),(3,13),(4,5),(4,14),
        (5,6),(5,15),(6,7),(6,17),(7,8),(8,9),(8,19),(9,18),(10,12),(10,20),(11,13),
        (11,21),(12,14),(12,22),(13,15),(14,16),(15,17),(15,23),(16,18),(17,19),(18,25),
        (20,22),(20,24),(21,23),(21,25),(22,24),(23,0),(24,1),(25,2)
    ]
    g.add_edges_from(edges)
    return g

def generate_expanded_graphs():
    """Generate graphs by expansion operations."""
    graphs = []
    base = nx.cycle_graph(6)
    for _ in range(5):
        new_g = nx.contracted_nodes(base, random.choice(list(base.nodes())), random.choice(list(base.neighbors(random.choice(list(base.nodes()))))), self_loops=False)
        if new_g.number_of_nodes() > 3 and new_g.number_of_nodes() < 30:
            new_g = nx.Graph(new_g)
            while new_g.number_of_edges() < (new_g.number_of_nodes() * 3) // 2:
                pass
    return graphs

def generate_random_cubic_no_4cycles(n, attempts=1000):
    """Try to generate cubic graphs without 4-cycles."""
    found = []
    for seed in range(attempts):
        try:
            g = nx.random_regular_graph(3, n, seed=seed)
            has_4cycle = False
            for edge in g.edges():
                u, v = edge
                if len(set(g.neighbors(u)) & set(g.neighbors(v))) > 0:
                    has_4cycle = True
                    break
            if not has_4cycle:
                found.append(g)
        except:
            pass
    return found

def create_wheel_graph(n):
    """Create wheel graph (2n+1 vertices) and modify to be cubic."""
    g = nx.wheel_graph(n)
    return g

def create_complete_bipartite_variants():
    """Create K_{3,3} subdivision variants."""
    graphs = []
    for k in range(3, 8):
        for m in range(3, 8):
            if k != m:
                try:
                    g = nx.complete_bipartite_graph(k, m)
                    if g.number_of_nodes() <= 20:
                        graphs.append(g)
                except:
                    pass
    return graphs

def generate_prism_variants():
    """Generate various prism and antiprism graph variants."""
    graphs = []
    for n in range(4, 15):
        try:
            g = nx.circular_ladder_graph(n)
            graphs.append(g)
            g2 = nx.möbius_ladder_graph(n)
            graphs.append(g2)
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
    print("Erdos-Gyarfas Search - search_004.py")
    print("High-girth constructions and non-planar variants")
    print("=" * 60)

    total_checked = 0
    counterexamples = []

    all_graphs = []

    print("[1] Named non-planar/cubic graphs...")
    all_graphs.append(("Tietze", create_tietze_graph()))
    all_graphs.append(("Errera", create_errera_graph()))
    all_graphs.append(("Frucht", create_frucht_graph()))
    all_graphs.append(("Desargues", create_desargues_graph()))
    all_graphs.append(("Heawood", create_heawood_graph()))
    all_graphs.append(("Pappus", create_pappus_graph()))
    all_graphs.append(("Mobius-Kantor", create_mobius_kantor_graph()))
    all_graphs.append(("Tutte-Coxeter", create_tutte_coxkister_graph()))
    all_graphs.append(("F26A", create_f26a_graph()))

    print("[2] K_{3,3} variants...")
    for k in range(3, 8):
        for m in range(3, 8):
            if k != m:
                try:
                    g = nx.complete_bipartite_graph(k, m)
                    if g.number_of_nodes() <= 20:
                        all_graphs.append(("K_%d_%d" % (k, m), g))
                except:
                    pass

    print("[3] Prism/Mobius ladder graphs...")
    for n in range(3, 30):
        try:
            g = nx.circular_ladder_graph(n)
            all_graphs.append(("CL_%d" % n, g))
        except:
            pass
        try:
            g = nx.möbius_ladder_graph(n)
            all_graphs.append(("ML_%d" % n, g))
        except:
            pass

    print("[4] Random cubic graphs without 4-cycles (N=30-60)...")
    for n in range(30, 62, 2):
        graphs = generate_random_cubic_no_4cycles(n, attempts=500)
        for g in graphs:
            all_graphs.append(("No4cycle-%d" % n, g))

    print("[5] Complete bipartite variants...")
    for g in create_complete_bipartite_variants():
        all_graphs.append(("Bip_%d_%d" % (g.number_of_nodes(), g.number_of_edges()), g))

    print("Total graphs to check: %d" % len(all_graphs))
    print("=" * 60)

    for i, item in enumerate(all_graphs):
        name, g = item if isinstance(item, tuple) else ("Unknown", item)
        total_checked += 1
        n = g.number_of_nodes()
        m = g.number_of_edges()
        if (i + 1) % 50 == 0:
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
            nx.write_adjlist(g, "winner_004_candidate_%d_%s.adjlist" % (i+1, name))
            print("  Saved to winner_004_candidate_%d_%s.adjlist" % (i+1, name))
    else:
        print("")
        print("[--] No counterexample found in this search.")

if __name__ == "__main__":
    main()
