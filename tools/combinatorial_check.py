"""
Minimal combinatorial checker for Conway K_99 problem.

Only used when reasoning demands verification of small cases.
Not a brute-force solver — just a reasoning aid.
"""

from itertools import combinations
import math

def edge_count(n):
    return n * (n - 1) // 2

def possible_decompositions(n):
    """Find all (R, B) such that 3R + 4B = C(n,2)"""
    total = edge_count(n)
    solutions = []
    for R in range(0, total // 3 + 1):
        remaining = total - 3 * R
        if remaining >= 0 and remaining % 4 == 0:
            B = remaining // 4
            solutions.append((R, B))
    return solutions

def verify_degree_constraints(n, R, B):
    """
    For a decomposition into R red triangles and B blue 4-cycles,
    each vertex has degree n-1 = 98.
    
    In red triangles, each vertex in a triangle has 2 red edges in that triangle.
    In blue 4-cycles, each vertex in a 4-cycle has 2 blue edges in that 4-cycle.
    
    So for each vertex v:
    deg_red(v) = 2 * (number of red triangles containing v)
    deg_blue(v) = 2 * (number of blue 4-cycles containing v)
    deg_red(v) + deg_blue(v) = n - 1
    """
    # Each vertex appears in r_v red triangles, giving 2*r_v red edges
    # Each vertex appears in b_v blue 4-cycles, giving 2*b_v blue edges
    # So 2*r_v + 2*b_v = n - 1 → r_v + b_v = (n-1)/2
    
    if (n - 1) % 2 != 0:
        return False, "n-1 must be even"
    
    return True, f"Each vertex must be in {(n-1)//2} total subgraphs (triangles + 4-cycles)"

def main():
    n = 99
    total = edge_count(n)
    print(f"K_{n}: {total} edges")
    print()
    
    solutions = possible_decompositions(n)
    print(f"Possible (R, B) decompositions with 3R + 4B = {total}:")
    for R, B in solutions:
        ok, msg = verify_degree_constraints(n, R, B)
        print(f"  R={R:4d} red triangles, B={B:4d} blue quads -> {msg}")
    print()
    print(f"Total solutions: {len(solutions)}")
    
    # Additional constraints
    print()
    print("Additional constraints:")
    print(f"  99 ≡ 3 (mod 8), so K_99 can't be pure-C_4 decomposable")
    print(f"  99 ≡ 3 (mod 6), so STS(99) EXISTS (pure red Steiner system possible)")
    print(f"  Mixed decomposition is the open question")

if __name__ == "__main__":
    main()
