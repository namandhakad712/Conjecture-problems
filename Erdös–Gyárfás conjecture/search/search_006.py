#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas Counterexample Search - search_006.py
Construction-based approaches: subdivisions, graph products, Cayley graphs
"""
import random
import networkx as nx

def check_power_of_2_cycles(g, max_check=64):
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
                        stack.append((next_node, current, path + [next_node], visited | {next_node}))
    return None

def create_subdivision(g, iterations=1):
    """Subdivide each edge once."""
    result = g.copy()
    for _ in range(iterations):
        edges = list(result.edges())
        for u, v in edges:
            w = result.number_of_nodes()
            result.add_node(w)
            result.add_edge(u, w)
            result.add_edge(w, v)
            result.remove_edge(u, v)
    return result

def create_expanded_cycle_base(m, n):
    """Create cycle base with expanded vertices."""
    g = nx.Graph()
    for i in range(m):
        g.add_edge(i, (i + 1) % m)
    return g

def generate_subdivision_variants():
    """Generate subdivisions of known graphs."""
    graphs = []
    bases = [
        nx.petersen_graph(),
        nx.heawood_graph(),
    ]
    for base in bases:
        for iters in range(1, 3):
            sub = create_subdivision(base, iterations=iters)
            if sub.number_of_nodes() <= 100:
                graphs.append(sub)
    return graphs

def generate_cayley_dihedral_large():
    """Generate Cayley graphs of dihedral groups."""
    graphs = []
    for n in range(8, 60):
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
            graphs.append(g)
    return graphs

def generate_cayley_quaternions():
    """Generate Cayley graphs of quaternion group Q8."""
    g = nx.Graph()
    nodes = ['e', 'i', 'j', 'k', '-e', '-i', '-j', '-k']
    g.add_nodes_from(nodes)
    edges = [
        ('e', 'i'), ('e', 'j'), ('e', 'k'),
        ('i', '-i'), ('j', '-j'), ('k', '-k'),
        ('i', 'j', 'k'), ('j', 'i', '-k'),
    ]
    for a, b in [('i','j'), ('j','k'), ('k','i')]:
        g.add_edge(a, b)
        g.add_edge(b, '-' + a)
        g.add_edge('-' + a, '-' + b)
        g.add_edge('-' + b, a)
    return [g]

def generate_möbius_ladder_expanded(n_range):
    """Generate expanded Mobius ladders."""
    graphs = []
    for n in range(5, 40):
        try:
            g = nx.möbius_ladder_graph(n)
            sub = create_subdivision(g, iterations=1)
            if sub.number_of_nodes() <= 100:
                graphs.append(sub)
        except:
            pass
    return graphs

def generate_random_regular_4free_large(n, count=100):
    """Generate large random cubic graphs with no 4 or 5 cycles (attempt)."""
    found = []
    for seed in range(count):
        try:
            g = nx.random_regular_graph(3, n, seed=seed)
            has_forbidden = False
            for u, v in g.edges():
                common = set(g.neighbors(u)) & set(g.neighbors(v))
                if len(common) > 0:
                    has_forbidden = True
                    break
            if not has_forbidden:
                found.append(g)
        except:
            pass
    return found

def generate_klein_graphs():
    """Generate Klein graph variants."""
    graphs = []
    try:
        g = nx.klein_graph()
        graphs.append(g)
    except:
        pass
    try:
        g = nx.bull_graph()
        graphs.append(g)
    except:
        pass
    return graphs

def check_counterexample(g):
    result = check_power_of_2_cycles(g, max_check=64)
    return (True, None) if result is None else (False, result)

def main():
    print("=" * 60)
    print("Erdos-Gyarfas Search - search_006.py")
    print("Construction-based: subdivisions, Cayley, expansions")
    print("=" * 60)

    counterexamples = []
    all_graphs = []

    print("[1] Subdivisions of known graphs...")
    all_graphs.extend(generate_subdivision_variants())

    print("[2] Dihedral Cayley graphs...")
    all_graphs.extend(generate_cayley_dihedral_large())

    print("[3] Mobius ladder subdivisions...")
    all_graphs.extend(generate_möbius_ladder_expanded(range(5, 40)))

    print("[4] Klein and other small graphs...")
    all_graphs.extend(generate_klein_graphs())

    print("[5] Large random cubic no-4cycle (N=80-100)...")
    for n in range(80, 102, 2):
        graphs = generate_random_regular_4free_large(n, count=100)
        all_graphs.extend(graphs)

    print("Total graphs to check: %d" % len(all_graphs))
    print("=" * 60)

    for i, g in enumerate(all_graphs):
        if (i + 1) % 50 == 0:
            print("Progress: %d/%d | n=%d" % (i+1, len(all_graphs), g.number_of_nodes()))

        is_ce, cycle = check_counterexample(g)
        if is_ce:
            print("[!!] POTENTIAL COUNTEREXAMPLE #%d: n=%d, m=%d" % (len(counterexamples)+1, g.number_of_nodes(), g.number_of_edges()))
            counterexamples.append(g)

    print("")
    print("=" * 60)
    print("RESULTS: Checked %d graphs, found %d candidates" % (len(all_graphs), len(counterexamples)))
    print("=" * 60)

    if counterexamples:
        print("")
        print("[!!] Potential counterexamples found!")
        for i, g in enumerate(counterexamples):
            print("  Candidate #%d: n=%d, m=%d" % (i+1, g.number_of_nodes(), g.number_of_edges()))
            nx.write_adjlist(g, "winner_006_candidate_%d.adjlist" % (i+1))
    else:
        print("[--] No counterexample found.")

if __name__ == "__main__":
    main()
