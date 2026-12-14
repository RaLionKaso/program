k1, m, k2, p2, n2 = map(int, input().split())

entrances = set()
floors = set()

for k in range(1, max(k1, k2) + 2):
    num = (k2 - 1) // k
    if num // m + 1 == p2 and num % m + 1 == n2:
        num1 = (k1 - 1) // k
        entrances.add(num1 // m + 1)
        floors.add(num1 % m + 1)

if len(entrances) == 0:
    print(-1, -1)
else:
    p1 = entrances.pop() if len(entrances) == 1 else 0
    n1 = floors.pop() if len(floors) == 1 else 0
    print(p1, n1)
