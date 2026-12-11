input = 5
for row in range(1, input+1):
    #print(' ', end = " ")
    for col in range(1, (input  +1)):
        if row == 1 or col == input or row == col :
               print('*', end = " ")
        else:
            print(' ', end = " ")
      
    print()