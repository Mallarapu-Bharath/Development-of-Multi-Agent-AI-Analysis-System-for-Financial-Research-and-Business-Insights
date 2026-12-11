input1 = 4
input2 = 8
for row in range(1, input1 + 1):
    for col in range(1, input2 + 1):
        if row == 1 or row == input1 or col == 1 or col == input2:
            print('*', end = " ")
        else:
            print(' ', end = " ")
    print()

        