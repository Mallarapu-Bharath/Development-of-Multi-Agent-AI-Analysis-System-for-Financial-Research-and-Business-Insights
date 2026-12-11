l = [11,2, 25, 10, 13]
for i in range(len(l)):
    count = 0
    num = l[i]
    for j in range(1, num +1):
        if num % j == 0:
            count += 1
    if count == 2:
        l[i]= 'prime'
    
    else:
        if num % 2 == 0:
            l[i] = 'even'
        else:
            l[i] ='odd'
print(l)