#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas - Mega search with different random seeds
"""
import networkx as nx
import time

def fast_check(g):
    target = {4, 8, 16, 32}
    for start in g.nodes():
        for nb in g.neighbors(start):
            stack = [(nb, start, [start, nb], {nb})]
            while stack:
                curr, par, path, vis = stack.pop()
                for nxt in g.neighbors(curr):
                    if nxt == par: continue
                    L = len(path)
                    if nxt == start and L in target:
                        return L
                    if nxt not in vis and L < 16:
                        stack.append((nxt, curr, path+[nxt], vis|{nxt}))
    return None

def cubic_check(g):
    n = g.number_of_nodes()
    return n >= 4 and n % 2 == 0 and g.number_of_edges() == (n*3)//2 and all(g.degree(v)==3 for v in g)

t0 = time.time()
print("MEGA SEARCH: Multiple seed ranges")
print("=" * 50)
checked = found = 0

# Try many different seed ranges
for seed_base in [0, 10000, 50000, 100000, 200000, 500000, 1000000]:
    print("\nSeed base: %d" % seed_base)
    for n in range(50, 1002, 25):
        if time.time()-t0 > 600: break
        for seed_offset in range(20):
            try:
                g = nx.random_regular_graph(3, n, seed=seed_base + seed_offset)
                if not cubic_check(g): continue
                cycle = fast_check(g)
                checked += 1
                if cycle is None:
                    found += 1
                    print("  [!!] n=%d seed=%d" % (n, seed_base + seed_offset))
                    nx.write_adjlist(g, "WINNER_%d_%d.adjlist" % (n, seed_base+seed_offset))
            except: pass
    if time.time()-t0 > 600: break

print("\n" + "=" * 50)
print("Checked: %d, Found: %d, Time: %.1fs" % (checked, found, time.time()-t0))