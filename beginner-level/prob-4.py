# Problem-4: Check if a Word is a Palindrome
# Write a function that checks if a word or phrase is the same when reversed, ignoring spaces and punctuation.
#
# Input: "Madam"
#
# Output: True
#
# Hint: Normalize the string and compare it to its reverse.
Input= "Madam"
Sample_a = list(Input.lower())
Sample_b = Sample_a
Sample_b.reverse()
if Sample_b == Sample_a:
    print(True)
else:
    print(False)