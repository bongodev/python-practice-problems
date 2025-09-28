# Check if a Number is Prime
import math
inp=33
fl=True
ii=int(math.sqrt(inp))
for i in range(2,ii):
    if inp%i==0:
        fl=False

if fl:print("Prime Number")
else:print("Not prime number")