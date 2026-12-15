n, m = map(int, input().split())

ans = []

list1 = []
list2 = []

if n!=0:
    list1 = list(map(int, input().split()))
if m!=0:
    list2 = list(map(int, input().split()))

# If either list is empty then copy the other list to the answer
if len(list1) == 0: 
    ans = list2.copy()
elif len(list2) == 0:
    ans = list1.copy()

# merging list1 and list2
else:
    i, j = 0, 0

    while i<n and j<m:
        if list1[i] <= list2[j]:
            ans.append(list1[i])
            i+=1
        elif list2[j] < list1[i]:
            ans.append(list2[j])
            j+=1
    
    while i<n:
        ans.append(list1[i])
        i+=1
    
    while j<m:
        ans.append(list2[j])
        j+=1

while len(ans)!=0 and ans[0] < 0:
    ans.pop(0)

print(" ".join(map(str, ans)) if ans else "[]")

# Thanks guys, i learned in merging we should keep the duplicates and validate the output format!!