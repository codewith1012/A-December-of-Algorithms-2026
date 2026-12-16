n, m = map(int, input().split())
order = list(map(int, input().split()))
friends = set(map(int, input().split()))

ans = [person for person in order if person in friends]

print(" ".join(map(str, ans)))