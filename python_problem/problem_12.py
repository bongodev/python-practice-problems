#Find the common items between the lists and make SUM of the new list items which are common between the lists.
list1 = [3, 5, 7, 4, 8, 8]

list2 = [4, 9, 8, 7, 1,1, 13]

common_list=[]
for i in list1:
    if i in list2:
        common_list.append(i)



print(list(set(common_list)))
