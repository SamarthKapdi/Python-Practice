print('Samarth Kapdi, 0863CS231141')

def first_n_primes(N):
    # Function to generate first N prime numbers
    primes = []
    num = 2
    count = 0
    while count < N:
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
            count += 1
        num += 1
    return primes
N = int(input('Enter value of N: '))  # Take input from user
# Print the list of first N prime numbers
print(f'First {N} prime numbers: {first_n_primes(N)}')
