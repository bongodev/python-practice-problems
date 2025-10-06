# Problem-1: Reverse a String Without Slicing
# You are building a simple text utility tool for your web app. One of the requirements is to reverse a string input by a user.
#
# Input: "bongodev"
#
# Output: "vedognob"
#
# Hint: Use a loop to read the string from end to start.
inpt = "bongodev"

out_a= [x for x in inpt]
out_a.reverse()
print("".join(out_a))

