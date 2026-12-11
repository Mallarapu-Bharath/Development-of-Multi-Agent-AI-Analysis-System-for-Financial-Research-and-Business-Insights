input = 7
space = input // 2
star = 1
for row in range(1, input + 1):
    for col1 in range(1, space + 1):
        print(' ', end = " ")
    for col2 in range(1, star + 1):
        if col2 == 1 or col2 == star:
            print('*', end= " ")
        else:
            print(' ', end= " ")
    print()
    if row < input // 2 + 1:
        space -= 1
        star += 2
    else:
        space += 1
        star -= 2