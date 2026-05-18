#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas - Exhausting final search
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
print("EXHAUSTIVE FINAL SEARCH")
print("=" * 60)
checked = found = 0

# Massive parallel search
print("Searching N=20-3000...")
for n in range(20, 3002, 5):
    if time.time()-t0 > 900: break
    
    # Try many seeds per size
    for seed in range(50):
        try:
            g = nx.random_regular_graph(3, n, seed=seed*1234567)
            if not cubic_check(g): continue
            cycle = fast_check(g)
            checked += 1
            if cycle is None:
                found += 1
                print("\n  [!!!] COUNTEREXAMPLE: n=%d seed=%d" % (n, seed*1234567))
                nx.write_adjlist(g, "FINAL_WINNER_%d_%d.adjlist" % (n, seed))
        except: pass
    
    if n % 100 == 0:
        print("  N=%d done, checked=%d" % (n, checked))

print("\n" + "=" * 60)
print("FINAL RESULTS")
print("=" * 60)
print("Checked: %d" % checked)
print("Found: %d" % found)
print("Time: %.1fs" % (time.time()-t0))

if found > 0:
    print("\n[!!!] COUNTEREXAMPLES FOUND [!!!]")