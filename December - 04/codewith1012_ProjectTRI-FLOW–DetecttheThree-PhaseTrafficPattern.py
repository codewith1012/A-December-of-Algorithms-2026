n = int(input())
speeds = list(map(int, input().split()))

i=0
pattern = []
valid = 'true'

while i < n:
    if i<n-1:
        if speeds[i+1] > speeds[i]:
            if pattern:
                if pattern[-1] != 'I':
                    pattern.append('I')
            else:
                pattern.append('I')
        elif speeds[i+1] < speeds[i]:
            if pattern:
                if pattern[-1] != 'D':
                    pattern.append('D')
            else:
                pattern.append('D')
        else:
            valid = 'false'
            break
    i+=1

if valid == 'false':
    print(valid)
else:
    valid = 'true' if pattern == ['I', 'D', 'I'] else 'false'
    print(valid)