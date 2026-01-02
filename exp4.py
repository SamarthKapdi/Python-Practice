print('Samarth Kapdi, 0863CS231141')  

# Input list of numbers
nums = input('Enter numbers separated by space: ')  
nums_list = [float(x) for x in nums.split()]  # Convert input to list

# Find maximum
max_num = nums_list[0]  # Assume first is max
for n in nums_list:
    if n > max_num:
        max_num = n  # Update max if found

print(f'Maximum number is {max_num}')  # Output
