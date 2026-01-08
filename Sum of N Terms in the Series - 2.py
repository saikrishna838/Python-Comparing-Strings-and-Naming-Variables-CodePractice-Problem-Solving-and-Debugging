x = float(input())
n = int(input())

total = 0

for i in range(1, n + 1):
    power = x ** i
    total = total + power
rounding = round(total, 4)
print(rounding)