for num in range(1, 101):
    count = 0
    for val in range(1, num +1):
        if num % val == 0:
            count += 1
    if count == 2:
        print(f"{num} is a prime number.")
    else:
        print(f"{num} is not a prime number.")