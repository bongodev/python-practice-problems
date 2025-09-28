#Compare the two dictionaries and find the common items based on KEYs of the dictionaries

dict1 = {'age': 13, 'id': 12, 'address': 'Banani', 'course': 'Python'}

dict2 = {'address': 'Rupnagar', 'id': 25, 'course': 'MERN'}
new_list=[]

for i in dict2:
    if i in dict1:
        new_list.append(dict1[i])
        new_list.append(dict2[i])

print(new_list)
