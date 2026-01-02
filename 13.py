a= int(input('Enter the rows:'))
b= int(input('Enter the columns:'))
for i in range(a):
    for j in range(b):
        print('*', end = ' ')
    print()
    print()
    for i in range(a):
        for j in range(a):
            if i == j or i + j == a - 1:
                print('*', end='')
            else:
                print(' ', end='')
        print()
    print()
    for i in range(a):
        for j in range(i+1):
            print('*', end = ' ')
        print()