s = input().strip()

values = { 'M' : 1000, 'D' : 500, 'C' : 100, 'L': 50, 'X' : 10, 'V': 5, 'I' : 1}

def calculate_sum(value):
    sum = 0
    while value>0:
        digit = value%10
        sum += digit
        value //= 10
    return sum

fin_value = 0

for i in range(len(s)):
    if i < len(s)-1 and values[s[i]] < values[s[i+1]]:
        fin_value -= values[s[i]]
    else:
        fin_value += values[s[i]]

digit_sum = calculate_sum(fin_value)

print(fin_value, digit_sum)

        

