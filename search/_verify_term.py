def check_base(n, b, max_d):
    while n:
        if n % b > max_d:
            return False
        n //= b
    return True

oeis = [0, 1, 10, 756, 757, 3160, 3186, 3187, 3250, 7560, 7561, 7651, 20007, 59548377, 59548401]
for n in oeis:
    ok = check_base(n,3,1) and check_base(n,5,2) and check_base(n,7,3)
    print(f'n={n}: {"PASS" if ok else "FAIL"}')
