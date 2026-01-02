print('Samarth Kapdi, 0863CS231141')

# Input rows and columns
r = int(input('enter rows :'))
c = int(input('enter column :'))

# Pyramid pattern 
print('\nPyramid Pattern:')
for i in range(1, r+1):
    print(' ' * (r - i), end='')
    print('* ' * i)

# Box pattern
print('\nBox Pattern:')
for i in range(r):
    for j in range(c):
        if i == 0 or j == 0 or i == r-1 or j == c-1:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()

# Cross pattern
print('\nCross Pattern:')
for i in range(r):
    for j in range(c):
        if i == j or i + j == c - 1:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
