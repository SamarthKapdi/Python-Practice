print('Samarth Kapdi, 0863CS231141')  
dict1 = {}
odd = 0

# Take string input from user
text = input('enter a string :')

# Count frequency of each character
for i in text:
	if i not in dict1.keys():
		dict1[i] = 1
	else:
		dict1[i] = dict1[i] + 1

# Count odd frequency characters
for a in dict1.values():
	if a % 2 != 0:
		odd = odd + 1

# If more than one odd frequency, not a palindrome anagram
if odd > 1:
	print('not a palindrome')
else:
	print('palindrome')

