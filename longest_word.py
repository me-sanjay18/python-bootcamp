# Homework - Finding the Longest Word

# A list of words
words = ["apple", "banana", "cherry", "watermelon", "grape"]
print("Words:", words)

# Use max() with a lambda key based on string length
longest_word = max(words, key=lambda word: len(word))

print("Longest word:", longest_word)
print("Length:", len(longest_word))
