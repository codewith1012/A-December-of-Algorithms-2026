# n, m, k = map(int, input().split())
# a = list(map(int, input().split()))
# b = list(map(int, input().split()))

# i, j = 0, 0

# temp = []

# while i<n and j<m:
#     if a[i] < b[j]:
#         temp.append(a[i])
#         i+=1
#     else:
#         temp.append(b[j])
#         j+=1

# while i<n:
#     temp.append(a[i])
#     i+=1

# while j<m:
#     temp.append(b[j])
#     j+=1

# print(temp[k-1])


# Optimised solution
n, m, k = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

i, j = 0, 0

temp = 0
tar = k-1

while i<n and j<m:
    if a[i] < b[j]:
        if temp == tar:
            print(a[i])
        i+=1
        temp+=1
    else:
        if temp == tar:
            print(b[j])
        j+=1
        temp+=1

while i<n:
    if temp == tar:
        print(a[i])
    i+=1
    temp+=1

while j<m:
    if temp == tar:
        print(b[j])
    j+=1
    temp+=1

# Helped me to learn a new way where the Space Complexity is O(1)