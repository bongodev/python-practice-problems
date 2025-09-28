inp=5
def calculate_factorial(inp):
    if inp==0 or inp==1:
        return 1
    return inp*calculate_factorial(inp-1)

print(calculate_factorial(inp))