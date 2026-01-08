n = int(input())

for row in range(n):
    zeroes = "0 " * (2 * row + 1)
    dots = ". " * (n - row - 1)
    each_row = dots + zeroes + dots
    print(each_row)
    
for row in range (1, n):
    zeroes = "0 " * (2 *(n - row) - 1)
    dots = ". " * (row)
    each_row = dots + zeroes + dots
    print(each_row)