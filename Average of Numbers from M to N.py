m = int(input())
n = int(input())

number = 0
count = 0

for i in range(m, n + 1):
    number = number + i
    count = count + 1
    
print(number) 
average = number / count
print(average)