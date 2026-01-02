#slicing on list
# syntax--> list [start: stop: step]
#pos 0 1 2 3 4 5 6
arr = [10,20,30,40,50,60,70]

#  -7 -6 -5 -4 -3 -2 -1


print (arr[2:6]) # [30, 40, 50, 60] # start index is inclusive and stop index is exclusive
print (arr[ 2:6:2]) # [30, 50] # here step is 2, so it will take every 2nd element
print (arr[ :4])#start by default from 0 to 3
print (arr[3:])#start from 3 to end