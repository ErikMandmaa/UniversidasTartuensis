n = int(input())
a = list(map(int, input().split()))

alla = 1  
ules = 0

alla = 0
ules = 1 

for i in range(1, n):
    if a[i] < a[i - 1]:
        alla = max(alla, ules + 1)
    elif a[i] > a[i - 1]:
        if alla > 0:
            ules = max(ules, alla + 1)

print(max(alla, ules))