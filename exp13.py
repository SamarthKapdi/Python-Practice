print('Samarth Kapdi, 0863CS231141')  #~#

filename = input('Enter text file name: ')  #~#

word_count = {}
with open(filename, 'r') as f:
    for line in f:
        words = line.split()  # Split line into words
        for word in words:
            word = word.lower()  # Convert to lowercase
            if word in word_count:
                word_count[word] += 1  # Increment count
            else:
                word_count[word] = 1  # First occurrence

max_freq = max(word_count.values())  # Find max frequency
most_freq_words = [w for w, c in word_count.items() if c == max_freq]

print('Most frequent word(s):', most_freq_words)  # Output
print('Frequency:', max_freq)
