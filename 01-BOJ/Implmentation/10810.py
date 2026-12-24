N, M = list(map(int, input().split()))

basket = [0 for _ in range(N)]

for a in range(M):
    i, j, k = list(map(int, input().split()))
    for b in range(i-1, j):
        if basket[b] > 0:
            basket[b] = 0

        basket[b] = k

print(*basket)
