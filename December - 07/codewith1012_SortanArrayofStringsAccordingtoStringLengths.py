n = int(input().strip())
arr = list(input().split())

len_str_map = {}

for string in arr:
    length = len(string)
    if length not in len_str_map:
        len_str_map[length] = []
    len_str_map[length].append(string)

sorted_dict = dict(sorted(len_str_map.items()))

print(' '.join(s for l in sorted_dict for s in sorted_dict[l]))

# Thanks guys, i understood about trailing whitespace issue.