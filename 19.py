def reverse_in_groups(arr, k):
    """
    Reverses the elements of an array in groups of size k.
    If the last group has fewer than k elements, it is also reversed.
    """
    i = 0
    while i < len(arr):
        # Define the slice to be reversed
        start = i
        end = i + k
        
        # Get the sublist to reverse
        sub_list = arr[start:end]
        
        # Reverse the sublist
        sub_list.reverse()
        
        # Put the reversed sublist back into the main list
        arr[start:end] = sub_list
        
        # Move to the next group
        i += k
    return arr

# Example usage:
my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
k = 3

print(f"Original list: {my_list}")
print(f"Reversing in groups of k = {k}")

reversed_list = reverse_in_groups(my_list, k)

print(f"List after reversing in groups: {reversed_list}")

# Example with a list size not perfectly divisible by k
my_list_2 = [1, 2, 3, 4, 5, 6, 7, 8]
k_2 = 3
print(f"\nOriginal list: {my_list_2}")
print(f"Reversing in groups of k = {k_2}")
reversed_list_2 = reverse_in_groups(my_list_2, k_2)
print(f"List after reversing in groups: {reversed_list_2}")