print('Samarth Kapdi, 0863CS231141')  
N = float(input('Enter number to find square root: '))  

# Initial guess
x = N / 2  # Initial guess

tolerance = 1e-6  # Accuracy level
while True:
    root = 0.5 * (x + N / x)  # Newton's formula
    if abs(root - x) < tolerance:
        break
    x = root  # Update guess

print(f'Square root of {N} is {root}')  # Output