#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Erdos-Gyarfas - Ultimate search with all graph types
"""
import networkx as nx
import time
import random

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

def make_cubic_from_watts(n, k, p):
    """Try to create cubic from Watts-Strogatz."""
    try:
        g = nx.watts_strogatz_graph(n, k, p)
        return None
    except:
        return None

t0 = time.time()
print("ULTIMATE SEARCH: All graph types")
print("=" * 60)
checked = found = 0

# 1. Random regular with huge seed range
print("\n[1] Random regular (huge seed range)...")
for n in range(50, 500, 10):
    for seed in range(100):
        try:
            g = nx.random_regular_graph(3, n, seed=seed*1000000)
            if not cubic_check(g): continue
            cycle = fast_check(g)
            checked += 1
            if cycle is None:
                found += 1
                print("  [!!] n=%d seed=%d" % (n, seed*1000000))
                nx.write_adjlist(g, "WINNER_ult_%d.adjlist" % n)
        except: pass

# 2. Newman-Watts-Strogatz
print("\n[2] Newman-Watts-Strogatz...")
for n in range(50, 300, 20):
    for seed in range(20):
        try:
            g = nx.newman_watts_strogatz_graph(n, 4, 0.1, seed=seed)
            if cubic_check(g):
                cycle = fast_check(g)
                checked += 1
                if cycle is None:
                    found += 1
                    print("  [!!] n=%d" % n)
        except: pass

# 3. Random graphs with degree constraints
print("\n[3] Configuration model...")
for n in range(50, 300, 25):
    for seed in range(20):
        try:
            # Create degree sequence
            seq = [3] * n
            g = nx.configuration_model(seq, seed=seed)
            g = nx.Graph(g)
            g.remove_edges_from(nx.selfloop_edges(g))
            if cubic_check(g):
                cycle = fast_check(g)
                checked += 1
                if cycle is None:
                    found += 1
                    print("  [!!] n=%d" % n)
        except: pass

print("\n" + "=" * 60)
print("Checked: %d, Found: %d, Time: %.1fs" % (checked, found, time.time()-t0))