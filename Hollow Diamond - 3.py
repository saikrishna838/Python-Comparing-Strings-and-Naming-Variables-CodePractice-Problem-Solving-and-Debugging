n = int(input())



star = 2 * n
row = "* " * star
print(row)

for i in range(1, n ):
    star = n - i 
    spaces = (2 * i) 
    row = "* " * star + "  " * spaces + "* " * star
    print(row)

for j in range(1, n + 1):
    star = j
    spaces = (2 * n) - (j * 2)
    row = "* " * star + "  " * spaces + "* " * star
    print(row)