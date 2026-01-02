def find_gcd(a, b):
	# Loop until b becomes 0
	while b != 0:
		# a, b values before swap
		a, b = b, a % b  # swap and remainder
		# a = new value, b = remainder
	return a

print('Samarth Kapdi, 0863CS231141')  
a = int(input('Enter first no.: '))   
b = int(input('Enter second number: '))

gcd = find_gcd(a, b)
print(f'GCD of {a} and {b} is {gcd}')  # Output
