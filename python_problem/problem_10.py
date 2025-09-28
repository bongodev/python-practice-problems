#The list below is the collection of the ages of people from a village. Clean up the data and store only numbers in
# another list.

data_list = [13, 24, 'Karim', {'name': 'guru'}, 45, 17]
new_data_list=[]
var=10
for i in data_list:
    if type(var)== type(i):
        new_data_list.append(i)

print(new_data_list)