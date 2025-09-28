#Problem-1: Reverse a String Without Slicing

input_string="bongodev"
result_string=""

for i in range(len(input_string)-1,-1,-1):
    result_string+=input_string[i]


print(result_string)


