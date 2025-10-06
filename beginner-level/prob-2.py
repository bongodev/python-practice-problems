# Problem-2: Count Vowels in a Sentence
# As part of a data-cleaning pipeline, count how many vowels are in a string to later analyze readability.
#
# Input: "Data Science is awesome"
#
# Output: 9
#
# Hint: Convert string to lowercase and check each character.


Input= "Data Science is awesome"
vowels= ['a', 'e', 'i', 'o', 'u']
count = 0
for x in Input.lower():
    for y in vowels:
        if x == y:
            count+=1
        else:
            pass
print(count)
