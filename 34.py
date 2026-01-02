dict1 ={}
even = 0
odd = 0

text = input('enter a string :') #~!  aabbbcc

for i in text:           #~!   i = a is a koy key banana hai
    if i not in dict1.keys():
        dict1[i] = 1     #~^  {'a' : 1 , 'b' : 1}
    else:
        dict1[i] = dict1[i] + 1   #~* {'a' : 2 'b' : 3}

for a in dict1.values():
    if a%2 != 0:
        odd = odd+1
if odd>1:
    print('not a palindrome')
else: print('palindrome')