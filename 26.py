def binary_search(arr, search, s, l):
    # rokne ki condition
    if s > l:
        return None
    else: 
        mid = (s + l) // 2 # find mid position
    # case 1 found at mid element
    if search == arr[mid]:
        return mid
    # case 2 search in left half
    elif search < arr[mid]:
        return binary_search(arr, search, s, mid - 1)
    # case 3 search in right half
    else:
        return binary_search(arr, search, mid + 1, l)
    

l1 = eval(input('enter sorted array :'))
search = int(input('Enter value to search: '))
s = 0               # set s pointer at 0
l = len(l1) - 1     # set l pointer at last index
result = binary_search(l1, search, s, l)
print("Result:", result)
# result me do chize aayegi ya to none ya to mid positon