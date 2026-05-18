"""
A131388 / A131389 generator using OEIS Rule 1.
Step 1: Try h in [-a(k), -1] that's unused and gives a(k)+h > 0 not in A(k).
         Pick greatest such h (closest to 0). Repeat Step 1 if success.
Step 2: Else pick least positive h unused with a(k)+h not in A(k).
"""
import sys

def generate(N):
    a = [0, 1]
    d = [0, 0]
    seen_a = {1}
    seen_d = {0}
    # Cursors for O(1) average lookups
    next_neg = -1  # for Step 1: we scan from -1 downward
    next_pos = 1   # for Step 2: we scan from 1 upward

    k = 1
    while len(a) - 1 < N:
        x = a[k]

        # Step 1: try negative h in [-x, -1]
        neg_found = False
        if x > 0:
            h = -1
            while h >= -x:
                if h not in seen_d and (x + h) > 0 and (x + h) not in seen_a:
                    neg_found = True
                    break
                h -= 1
            if neg_found:
                a.append(x + h)
                d.append(h)
                seen_a.add(x + h)
                seen_d.add(h)
                k += 1
                continue

        # Step 2: least positive h
        h = 1
        while True:
            if h not in seen_d and (x + h) not in seen_a:
                break
            h += 1
        a.append(x + h)
        d.append(h)
        seen_a.add(x + h)
        seen_d.add(h)
        k += 1

    return a[1:], d[1:]

def analyze(a, d):
    N = len(a)
    max_a = max(a)
    max_d = max(d)
    min_d = min(d)

    missing_a = []
    for i in range(1, max_a + 2):
        if i not in a:
            missing_a.append(i)
            if len(missing_a) >= 10:
                break

    missing_d = []
    for i in range(min_d, max_d + 1):
        if i not in d:
            missing_d.append(i)
            if len(missing_d) >= 10:
                break

    return {
        "N": N,
        "max_a": max_a,
        "max_d": max_d,
        "min_d": min_d,
        "missing_a_first_10": missing_a,
        "missing_d_first_10": missing_d,
    }

def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
    print(f"Generating {N} terms...")
    a, d = generate(N)
    print(f"Generated {len(a)} terms")
    print(f"First 20 a: {a[:20]}")
    print(f"First 20 d: {d[:20]}")
    print()

    r = analyze(a, d)
    print("=== Analysis ===")
    print(f"N = {r['N']}")
    print(f"max(a) = {r['max_a']}")
    print(f"max(d) = {r['max_d']}, min(d) = {r['min_d']}")
    print(f"First 10 positive ints NOT in a: {r['missing_a_first_10']}")
    print(f"First 10 ints NOT in d: {r['missing_d_first_10']}")

    # Verify against OEIS b-file first 20 terms
    oeis_a = [1, 2, 4, 3, 6, 10, 8, 5, 11, 7, 12, 19, 14, 22, 16, 9, 18, 28, 20, 31]
    oeis_d = [0, 1, 2, -1, 3, 4, -2, -3, 6, -4, 5, 7, -5, 8, -6, -7, 9, 10, -8, 11]
    match_a = a[:20] == oeis_a
    match_d = d[:21] == oeis_d
    print(f"\na matches OEIS A131388: {match_a}")
    print(f"d matches OEIS A131389: {match_d}")

    # Show first positions of small positive ints in a
    print("\nFirst occurrence of n in a(n):")
    pos_map = {v: i+1 for i, v in enumerate(a[:5000])}
    for n in range(1, 31):
        p = pos_map.get(n, "?")
        print(f"  {n}: a({p})")

if __name__ == "__main__":
    main()
