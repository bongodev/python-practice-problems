#Problem-3: Find Duplicates in a List
inp_lis=["ai", "ml", "python", "ml", "dl", "ai"]

imd_lis=[]
res_lis=[]
cnt=0
for i in inp_lis:
    if i not in imd_lis:
        imd_lis.append(i)
    else:
        res_lis.append(i)

print(res_lis)


