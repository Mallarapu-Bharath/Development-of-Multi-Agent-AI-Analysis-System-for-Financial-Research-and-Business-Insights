input = 5
for row in range(1, input + 1):
    for col in range(1, input + 1):
        if col >= row:
            print("*", end = " ")
        else:
            print(" ", end = " ")       
    print()