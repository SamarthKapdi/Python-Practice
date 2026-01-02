print('Samarth Kapdi, 0863CS231141')
def binary_search(arr, search, s, l):
    # element not found condition
    if s > l:
        return None
    else:
        mid = (s + l) // 2  # find mid position
        # case 1: found at mid element
        if search == arr[mid]:
            return mid
        elif search < arr[mid]:  # element is smaller, search left
            return binary_search(arr, search, s, mid-1)
        else:  # element is greater, search right
            return binary_search(arr, search, mid+1, l)

l1 = eval(input('enter sorted array : '))
search = int(input('enter element to be searched : '))
s = 0  # set s pointer at 0
l = len(l1) - 1  # set l pointer at last
result = binary_search(l1, search, s, l)
# returns None or mid position

if result is not None:
    print(f'element {search} found at {result}')
else:
    print('Not Found')

    