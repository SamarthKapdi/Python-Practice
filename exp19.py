print('Samarth Kapdi, 0863CS231141')

# Take array input from user
arr = input('Enter array elements separated by space: ')
if arr.strip() == '':
    print('Array cannot be empty.')
    exit()
arr = [int(x) for x in arr.split()]

# Take k value from user
try:
    k = int(input('Enter number of positions to right-rotate: '))
except ValueError:
    print('Invalid k value.')
    exit()

n = len(arr)
if n == 0:
    print('Array cannot be empty.')
    exit()
k = k % n if n > 0 else 0

# Right rotate array by k positions
if k == 0:
    print('Array after right rotation:', arr)
else:
    arr = arr[-k:] + arr[:-k]
    print('Array after right rotation:', arr)

    