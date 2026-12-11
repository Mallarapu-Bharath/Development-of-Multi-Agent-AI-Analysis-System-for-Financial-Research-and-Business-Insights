num = int(input("Enter the number: "))

a = num * 1
b = num * 2
c = num * 3

res = str(a) + str(b)+str(c)

if len(res) == 9 and len(set(res)) == 9 and '0' not in res:
    print(f'{num} is  a fascinating number {res}')
else:
    print("not fascanting number")