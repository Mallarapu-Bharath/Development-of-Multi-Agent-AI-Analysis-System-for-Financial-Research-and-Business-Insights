input = 5
space = 0
stars = input
for row in range(1, input + 1):
    for col1 in range(1, space + 1):
        print(' ', end = " ")
    for col2 in range(1, stars + 1):
        print("*", end = " ")
    print()
    stars -= 1
    space += 1