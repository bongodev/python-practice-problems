# Problem-1: Longest Word in a Sentence
# Build a function that extracts the longest word from user-generated content.
# Input: "Machine learning is fascinating"
# Output: "fascinating"
# Hint: Split string and use max() with key=len.

def longest_word(sentence):
    words = sentence.split()
    return max(words, key=len)

print(longest_word("Machine learning is fascinating"))  # Output: "fascinating"
