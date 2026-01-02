#dictionary
# key-value pairs
#key --> string '' ya phir int
# value --> string, numberr, list, dict
# behave as a structure, api, mapping
fruit = {} # empty dictionary
print(fruit) 

fruit = { 'Type': 'Apple', 
          'climate' : 'cold',
          'price' : 120 }
print(fruit['Type'])
#  
fruit = { 'Type':  [ 'apple', 'mango'],
            'climate' : 'cold',
            'price' : 120.80 }
print(fruit['Type'][1]) # gives mango as output

for i in fruit.items(): # will return key/ values in tuple
    print(i)    
for i in fruit.keys(): # will return only keys
    print(i, ':', fruit[i][1])  
for i in fruit.values(): # will return only values
    print(i)