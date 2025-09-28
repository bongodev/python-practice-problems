#Problem-2: Group Anagrams Together
input_list=["bat", "tab", "cat", "act"]
dictionary={}
li=[]
for words in input_list:
    key="".join(sorted(words))

    if key not in dictionary:
        dictionary[key]=[]
    dictionary[key].append(words)


print(list(dictionary.values()))


