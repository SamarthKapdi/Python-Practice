a = int(input('Enter the rows: '))
b= int(input('Enter the columns: '))
for i in range(a):
    for j in range(b):
        print('*', end = ' ')
    print()

    for i in range(a):
        for j in range(i+1):
            print('*', end = ' ')
        print()

"""
for a in range(0,6):
    for b in range(0,6):
        print(f"({a},{b})")
        print ('*', end = ' ')
        print()
"""