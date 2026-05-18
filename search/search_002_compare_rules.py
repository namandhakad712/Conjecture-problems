"""
Compare Rule 1 (negative-first) and Rule 2 (positive-first) for Kimberling sequences.

Rule 1 (A131388): Try negative h in [-a(k), -1] first; if none, try positive.
Rule 2 (A131393): Try positive h first; if none, try negative h in [-a(k), -1].

Both share the bound: h >= -a(k) so a(k)+h > 0.

Conjectures:
- Rule 1 a(n) is a permutation of the positive integers (OEIS)
- Rule 2 a(n) is a permutation of the positive integers (OEIS)
- d(n) is a permutation of the integers for both rules
"""
import sys

def generate(N, rule=1):
    a = [0, 1]
    d = [0, 0]
    seen_a = {1}
    seen_d = {0}

    k = 1
    while len(a) - 1 < N:
        x = a[k]

        if rule == 1:
            # Step 1 first: try negative h in [-x, -1]
            neg_found = False
            if x > 0:
                for h in range(-1, -x - 1, -1):
                    if h not in seen_d and (x + h) > 0 and (x + h) not in seen_a:
                        neg_found = True
                        break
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

        else:  # rule 2: positive first
            # Step 2 first: try positive h
            pos_found = False
            h = 1
            while True:
                if h not in seen_d and (x + h) not in seen_a:
                    pos_found = True
                    break
                h += 1
            if pos_found and h is not None:
                a.append(x + h)
                d.append(h)
                seen_a.add(x + h)
                seen_d.add(h)
                k += 1
                continue

            # Step 1: greatest negative h in [-x, -1]
            neg_found = False
            if x > 0:
                for h in range(-1, -x - 1, -1):
                    if h not in seen_d and (x + h) > 0 and (x + h) not in seen_a:
                        neg_found = True
                        break
            if neg_found:
                a.append(x + h)
                d.append(h)
                seen_a.add(x + h)
                seen_d.add(h)
                k += 1
                continue

            # Fallback: shouldn't happen
            raise RuntimeError(f"No valid h found at k={k}, x={x}")

    return a[1:], d[1:]

def main():
    N = 100
    print(f"Generating {N} terms with Rule 1 (negative-first)...")
    a1, d1 = generate(N, rule=1)
    print(f"First 30 a1: {a1[:30]}")
    print(f"First 30 d1: {d1[:30]}")
    print()

    print(f"Generating {N} terms with Rule 2 (positive-first)...")
    a2, d2 = generate(N, rule=2)
    print(f"First 30 a2: {a2[:30]}")
    print(f"First 30 d2: {d2[:30]}")
    print()

    # A131393 b-file first terms
    oeis_a131393 = [1, 2, 4, 3, 6, 10, 8, 5, 11, 7, 12, 19, 14, 22, 16, 9, 18, 28, 20, 31, 21, 33, 24, 13, 26, 40, 27, 42, 30, 15]
    print(f"OEIS A131393 first 30: {oeis_a131393}")

    match_r2 = a2[:30] == oeis_a131393
    print(f"Rule 2 matches A131393: {match_r2}")
    match_r1 = a1[:30] == oeis_a131393
    print(f"Rule 1 matches A131393: {match_r1}")

    # Find first divergence
    for i in range(min(len(a1), len(a2))):
        if a1[i] != a2[i]:
            print(f"\nFirst divergence at n={i+1}: Rule1 a={a1[i]}, Rule2 a={a2[i]}")
            break

    # Find first divergence from A131393 for Rule 1
    for i in range(min(len(a1), len(oeis_a131393))):
        if a1[i] != oeis_a131393[i]:
            print(f"A131388 first differs from A131393 at n={i+1}")
            break

    for i in range(min(len(a2), len(oeis_a131393))):
        if a2[i] != oeis_a131393[i]:
            print(f"Rule 2 first differs from A131393 at n={i+1}")
            if i < len(a1):
                print(f"  Rule1 has {a1[i]}, Rule2 has {a2[i]}, A131393 has {oeis_a131393[i]}")
            break

    # Check coverage
    print(f"\nRule 1: max(a)={max(a1)}, min(d)={min(d1)}, max(d)={max(d1)}")
    print(f"Rule 2: max(a)={max(a2)}, min(d)={min(d2)}, max(d)={max(d2)}")

    # Missing ints
    missing_a1 = sorted(set(range(1, 101)) - set(a1[:200]))[:10]
    missing_a2 = sorted(set(range(1, 101)) - set(a2[:200]))[:10]
    print(f"Rule 1 missing from [1,100] in first 200 terms: {missing_a1}")
    print(f"Rule 2 missing from [1,100] in first 200 terms: {missing_a2}")

if __name__ == "__main__":
    main()
