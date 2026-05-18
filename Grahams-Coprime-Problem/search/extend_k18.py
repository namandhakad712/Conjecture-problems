def check_base(n, b, max_d):
    while n:
        if n % b > max_d:
            return False
        n //= b
    return True

def check_digits(n):
    return check_base(n,3,1) and check_base(n,5,2) and check_base(n,7,3)

print("Counting candidates per k (base-3 enumeration):")
for k in range(1, 19):
    cnt = 0
    start = 2**(k-1) if k > 1 else 0
    for bits in range(start, 2**k):
        n = 0
        t = bits
        m = 1
        for _ in range(k):
            if t & 1:
                n += m
            t >>= 1
            m *= 3
        if check_base(n, 5, 2) and check_base(n, 7, 3):
            cnt += 1
    if cnt:
        max_n = 3**k - 1
        cands = 2**(k-1) if k > 1 else 1
        print(f'  k={k:2d}  n<={max_n:12,d}  found={cnt:3d}  density={cnt/cands*100:.4f}%')
