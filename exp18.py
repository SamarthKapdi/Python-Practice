print('Samarth Kapdi, 0863CS231141')

# Take list input from user
arr = eval(input('enter the element :'))
# Take k value from user
k = int(input('enter the k value :'))

# k value if greater than length of array
k = k % len(arr)

# Reverse the list at position k
new_arr = arr[-k:] + arr[:-k]
print(new_arr)
