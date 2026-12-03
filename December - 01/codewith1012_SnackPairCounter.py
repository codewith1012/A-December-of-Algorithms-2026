# n = int(input())
# points = list(map(int, input().split()))
# target = int(input())

# pairs = 0

# for i in range(n):
#     for j in range(i+1, n):
#         if points[i] + points[j] == target and j-i > 1:
#             pairs +=1

# print(pairs)

# Thanks Guys! This problem helped me to learn a new way of checking adjacent in an appropriate scenario. i.e j-i>1 technique. 


# Optimised Solution:
n = int(input())
points = list(map(int, input().split()))
target = int(input())

pairs = 0

seen = {}

j=0

for i in range(n):

    if i>=2:
        diff = target - points[j]
        seen[diff] = seen.get(diff, 0) + 1
        j+=1
    
    if points[i] in seen:
            pairs+=seen[points[i]]
    
print(pairs)

