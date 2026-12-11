N = int(input())
result = 0

for i in range(1, N):
    sum = i
    
    for x in list(str(i)):
        sum += int(x)

    if sum == N:
        result = i
        break
        
print(result)