#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas - Optimized super fast search
"""
import networkx as nx
import time
import sys

def check_cycles_fast(g):
    """Fast cycle check for 2^k cycles."""
    nodes = list(g.nodes())
    n = len(nodes)
    max_depth = 16
    
    for i in range(n):
        start = nodes[i]
        for neigh in g.neighbors(start):
            visited = {start, neigh}
            path = [start, neigh]
            queue = [(neigh, start, path, visited)]
            
            while queue:
                curr, parent, path, visited = queue.pop(0)
                
                if len(path) >= max_depth:
                    continue
                
                for next_node in g.neighbors(curr):
                    if next_node == parent:
                        continue
                    if next_node == start:
                        if len(path) in [4, 8, 16, 32]:
                            return len(path)
                    elif next_node not in visited:
                        queue.append((next_node, curr, path + [next_node], visited | {next_node}))
    return None

def is_cubic(g):
    n = g.number_of_nodes()
    return n >= 4 and n % 2 == 0 and g.number_of_edges() == (n * 3) // 2 and all(g.degree(v) == 3 for v in g.nodes())

def main():
    start = time.time()
    print("ERDOS-GYARFAS SUPER FAST SEARCH")
    print("=" * 50)
    
    checked = 0
    found = 0
    
    # Fast massive search
    print("Searching N=100-2000...")
    
    for n in range(100, 2002, 25):
        elapsed = time.time() - start
        if elapsed > 600:  # 10 min max
            break
            
        for seed in range(30):  # 30 per size
            try:
                g = nx.random_regular_graph(3, n, seed=seed)
                if not is_cubic(g):
                    continue
                    
                cycle = check_cycles_fast(g)
                checked += 1
                
                if cycle is None:
                    found += 1
                    print("  [!!] n=%d seed=%d" % (n, seed))
                    nx.write_adjlist(g, "WINNER_%d_%d.adjlist" % (n, seed))
                    
            except:
                pass
        
        if n % 100 == 0:
            print("  N=%d done, checked=%d" % (n, checked))
    
    print("=" * 50)
    print("Checked: %d, Found: %d, Time: %.1fs" % (checked, found, time.time()-start))

if __name__ == "__main__":
    main()