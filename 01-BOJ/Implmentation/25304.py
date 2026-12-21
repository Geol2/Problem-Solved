X = int(input())
N = int(input())

total = 0
for i in range(N):
    object_map = list(map(int, input().split()))
    total += (object_map[0] * object_map[1])

if X == total :
    print("Yes")
else:
    print("No")