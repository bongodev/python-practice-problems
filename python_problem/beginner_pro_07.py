#Problem-7: Find Missing Number in a Sequence

inp_lis=[1, 2, 4, 5]

for i in range(len(inp_lis)):
    if inp_lis[i]!=i+1:
        print(f"missing value = {i+1}")
        break