# LIST
#~! empty list (80% will be used in program - DSA)
list1 = []
#~* list with elements
list2 = [1,2,3,4,5] #~! elements/values can be of any data type
#~# user input
# list3 = eval(input('enter the elements :')) # Note: Using eval() with user input is a security risk.
#~! to add element into list or empty list --> use append function
list1.append('hello')
print(list1)
#~! or you can add a list to in append, here the elements are added into last position
list1.append(list2)
print(list1)