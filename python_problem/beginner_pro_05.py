#Problem-5: Flatten a Nested List
lis=[1, [2, 3], [4, [5]]]
new_lis=[]
var=5
def single_lis(lis):
    for i in lis:
        if type(var)==type(i):
            new_lis.append(i)
        else:
            single_lis(i)


for i in lis:
    single_lis(lis)

print(list(set(new_lis)))


