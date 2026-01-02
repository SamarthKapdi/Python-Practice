def merge_sort(arr):
	# logic to stop recursion
	if len(arr)>1:
		mid = len(arr)//2		# find mid element
		left = arr[:mid]
		right = arr[mid:]
		merge_sort(left)		# recursion
		merge_sort(right)		# recursion
		i=j=k=0
		while i<len(left) and j<len(right):
			#~# condition for left array
			if left[i] < right[j]:
				arr[k] = left[i]	
				i = i+1; k = k+1	
									
			else:
				arr[k] = right[j]	
				j = j+1; k = k+1	
									
		while i < len(left):
			arr[k] = left[i]		
			i = i+1; k = k+1		
									
		while j < len(right):
			arr[k] = right[j]		
			j = j+1; k = k+1		
									

arr = eval(input('enter the elements :'))
print('0863CS231141')
print('unsorted element :', arr)
merge_sort(arr)
print('sorted element :', arr)