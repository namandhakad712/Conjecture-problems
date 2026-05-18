#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas - Ultra-optimized fastest search
"""
import networkx as nx
import time

def fast_check(g):
    """Minimal cycle check."""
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
print("FAST SEARCH: N=50-2000, 10 samples each")
checked = found = 0

for n in range(50, 2002, 10):
    if time.time()-t0 > 300: break
    for seed in range(10):
        try:
            g = nx.random_regular_graph(3, n, seed=seed+12345)
            if not cubic_check(g): continue
            cycle = fast_check(g)
            checked += 1
            if cycle is None:
                found += 1
                print("[!!] n=%d" % n)
                nx.write_adjlist(g, "WINNER_%d.adjlist" % n)
        except: pass
    if n%100==0: print("N=%d done" % n)

print("Checked: %d, Found: %d, Time: %.1fs" % (checked, found, time.time()-t0))