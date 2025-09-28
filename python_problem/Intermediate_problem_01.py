#Problem-01 : Longest Word in a Sentence

text="Machine learning is fascinating"

list_text=text.split(" ")
print(list_text)
max_length=0
result=""
for i in list_text:
    if len(i)>max_length:
        max_length=len(i)
        result=i


print(result)



