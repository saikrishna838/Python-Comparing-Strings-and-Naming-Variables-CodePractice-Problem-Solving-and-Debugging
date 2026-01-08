n = int(input())

cumulative_sum = 0

for i in range(n):
    
    num = int(input())
    sum = cumulative_sum + num
    print(sum)
    cumulative_sum = sum