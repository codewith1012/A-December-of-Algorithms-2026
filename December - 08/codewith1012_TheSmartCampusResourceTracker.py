n = int(input())
reg = list(map(int, input().split()))

for i in range(1, n):
    reg[i] += reg[i-1]

print(" ".join(map(str, reg)))
