k1, m, k2, p2, n2 = map(int, input().split())

p1 = -1
n1 = -1

for k in range(1, max(k1, k2) + 2):
    a = (k2 - 1) // k
    p = a // m + 1
    n = a % m + 1
    if p == p2 and n == n2:
        b = (k1 - 1) // k
        new_p = b // m + 1
        new_n = b % m + 1
        if p1 == -1:
            p1 = new_p
            n1 = new_n
        else:
            if p1 != new_p:
                p1 = 0
            if n1 != new_n:
                n1 = 0

print(p1, n1)
