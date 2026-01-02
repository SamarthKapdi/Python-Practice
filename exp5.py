print('Samarth Kapdi, 0863CS231141')

def linear_search(arr, search):
	# loop i from 0 to last index
	for i in range(len(arr)):
		# case: element found at position i
		if arr[i] == search:
			return i
	# element not found in entire list
	return None

l1 = eval(input('enter array : '))       # list of numbers (unsorted allowed)
search = int(input('enter element to be searched : '))

result = linear_search(l1, search)       # either None or index

if result is not None:
	print(f'element {search} found at {result}')   # 0-based index
else:
	print('Not Found')
