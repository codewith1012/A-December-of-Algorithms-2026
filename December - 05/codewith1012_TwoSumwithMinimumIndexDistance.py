N, T, D = map(int, input().split())
A = list(map(int, input().split()))

i, j = -1, -1
diff = {}

for index in range(N):
    if A[index] in diff:
        if index - diff[A[index]] >= D:
            j = index
            i = diff[A[index]]
            break

    curr_diff = T - A[index]
    if curr_diff not in diff:
        diff[curr_diff] = index

print(i, j)