#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_002.py
Focus on non-planar cubic graph families: snarks, Petersen variants, generalized Petersen, Cayley graphs
"""
import itertools
import random
import math
import networkx as nx

def check_power_of_2_cycles(g, max_check=32):
    """Check for any cycle length that is a power of 2 up to max_check."""
    target_powers = []
    p = 2
    while p <= max_check:
        target_powers.append(p)
        p *= 2

    all_nodes = list(g.nodes())
    max_depth = max(target_powers) // 2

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

def generate_petersen_variants(n_range):
    """Generate generalized Petersen graphs and Petersen graph variants."""
    graphs = []
    for n in range(n_range[0], min(n_range[1], 100) + 1):
        if n < 5:
            continue
        try:
            for k in range(2, (n - 1) // 2):
                if math.gcd(n, k) == 1:
                    g = nx.generalized_petersen_graph(n, k)
                    if g.number_of_nodes() == 2 * n and g.number_of_edges() == 3 * n:
                        graphs.append(g)
        except:
            pass
    return graphs

def generate_prism_graphs(n_range):
    """Generate n-sided prism graphs (cubic, planar but non-trivial)."""
    graphs = []
    for n in range(n_range[0], min(n_range[1], 100) + 1):
        if n < 3:
            continue
        try:
            g = nx.circular_ladder_graph(n)
            graphs.append(g)
            g2 = nx.ladder_graph(n)
            graphs.append(g2)
        except:
            pass
    return graphs

def generate_mobius_ladder(n):
    """Generate Mobius ladder graph (twisted prism)."""
    if n < 3:
        return None
    g = nx.cycle_graph(2 * n)
    for i in range(n):
        g.add_edge(i, 2 * n - 1 - i)
    return g

def generate_cayley_cubic_cyclic(n):
    """Generate cubic Cayley graph for cyclic group Z_n."""
    if n < 6 or n % 2 != 0:
        return None
    g = nx.Graph()
    g.add_nodes_from(range(n))
    for i in range(n):
        g.add_edge(i, (i + 1) % n)
        g.add_edge(i, (i - 1) % n)
        g.add_edge(i, (i + n // 2) % n)
    if g.number_of_edges() == (n * 3) // 2:
        return g
    return None

def generate_cayley_dihedral(n):
    """Generate dihedral group Cayley graph (2n vertices)."""
    if n < 4:
        return None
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
    if g.number_of_edges() == 3 * n:
        return g
    return None

def generate_snark_like(n_range):
    """Generate snark-like cubic graphs (non-Hamiltonian snarks are potential counterexamples)."""
    graphs = []
    for n in range(n_range[0], n_range[1] + 1, 2):
        if n < 10 or n > 50:
            continue
        for seed in range(20):
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if g.number_of_edges() > 0:
                    graphs.append(g)
            except:
                pass
    return graphs

def generate_petersen_tenner():
    """Generate the Petersen graph and its subdivisions."""
    g = nx.petersen_graph()
    return [g]

def generate_mobius_ladders(n_range):
    """Generate Mobius ladder graphs."""
    graphs = []
    for n in range(n_range[0], min(n_range[1], 60) + 1):
        if n < 5:
            continue
        g = generate_mobius_ladder(n)
        if g:
            graphs.append(g)
    return graphs

def generate_graph_products():
    """Generate products of smaller graphs (Cartesian, tensor, strong)."""
    graphs = []
    try:
        p = nx.petersen_graph()
        c5 = nx.cycle_graph(5)
        c4 = nx.cycle_graph(4)
        c6 = nx.cycle_graph(6)
        c8 = nx.cycle_graph(8)

        g1 = nx.cartesian_product(p, c4)
        graphs.append(g1)
        g2 = nx.cartesian_product(c6, c4)
        graphs.append(g2)
        g3 = nx.tensor_product(c6, c4)
        graphs.append(g3)
        g4 = nx.cartesian_product(c8, c4)
        graphs.append(g4)
        g5 = nx.cartesian_product(c5, c5)
        graphs.append(g5)
    except:
        pass
    return graphs

def check_counterexample(g):
    """Returns (is_counterexample, found_cycle_length)."""
    result = check_power_of_2_cycles(g, max_check=32)
    if result:
        return False, result
    return True, None

def main():
    print("=" * 60)
    print("Erdos-Gyarfas Search - search_002.py")
    print("Non-planar & special cubic graph families")
    print("=" * 60)

    total_checked = 0
    counterexamples = []

    all_graphs = []

    print("[1] Petersen variants...")
    all_graphs.extend(generate_petersen_variants(range(5, 50)))

    print("[2] Petersen graph + subdivisions...")
    all_graphs.extend(generate_petersen_tenner())

    print("[3] Mobius ladders...")
    all_graphs.extend(generate_mobius_ladders(range(5, 50)))

    print("[4] Cayley cyclic graphs...")
    for n in range(10, 80, 2):
        g = generate_cayley_cubic_cyclic(n)
        if g:
            all_graphs.append(g)

    print("[5] Cayley dihedral graphs...")
    for n in range(6, 40):
        g = generate_cayley_dihedral(n)
        if g:
            all_graphs.append(g)

    print("[6] Graph products...")
    all_graphs.extend(generate_graph_products())

    print("[7] Snark-like random cubic...")
    all_graphs.extend(generate_snark_like(range(10, 50)))

    print("[8] Prism graphs...")
    all_graphs.extend(generate_prism_graphs(range(3, 50)))

    print("Total graphs to check: %d" % len(all_graphs))
    print("=" * 60)

    for i, g in enumerate(all_graphs):
        total_checked += 1
        n = g.number_of_nodes()
        m = g.number_of_edges()
        if (i + 1) % 20 == 0:
            print("Progress: %d/%d | n=%d, m=%d" % (i+1, len(all_graphs), n, m))

        is_ce, cycle = check_counterexample(g)
        if is_ce:
            print("[!!] POTENTIAL COUNTEREXAMPLE #%d: n=%d, m=%d" % (len(counterexamples)+1, n, m))
            counterexamples.append((n, m, g))
        elif cycle:
            pass

    print("")
    print("=" * 60)
    print("RESULTS: Checked %d graphs, found %d candidates" % (total_checked, len(counterexamples)))
    print("=" * 60)

    if counterexamples:
        print("")
        print("[!!] Potential counterexamples found!")
        for i, (n, m, g) in enumerate(counterexamples):
            print("  Candidate #%d: n=%d, m=%d" % (i+1, n, m))
            nx.write_adjlist(g, "winner_002_candidate_%d.adjlist" % (i+1))
            print("  Saved to winner_002_candidate_%d.adjlist" % (i+1))
    else:
        print("")
        print("[--] No counterexample found in this search.")
        print("    All specialized graph families contained 2^k cycles.")

if __name__ == "__main__":
    main()
