# Problem-3: Find Duplicates in a List
# You’re given a user-uploaded list of tags. Identify duplicates for suggestion cleanup.
#
# Input: ["ai", "ml", "python", "ml", "dl", "ai"]
#
# Output: ["ml", "ai"]
#
# Hint: Use a dictionary or set to track seen elements.
Input= ["ai", "ml", "python", "ml", "dl", "ai"]
Input_b= set(Input)
for i in Input_b:
    if Input.count(i) > 1:
        print(i)