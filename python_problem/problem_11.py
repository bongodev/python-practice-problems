#Find the most frequent character in the paragraph
rhyme="Twinkle, twinkle, little star. How I wonder what you are!"
new_dictionary={}

for i in rhyme:
    if i in new_dictionary:
        new_dictionary[i]+=1
    else:
        new_dictionary[i]=1

print(new_dictionary)
min_value=0
letter=""
for i in new_dictionary:
    if new_dictionary[i]>min_value:
        min_value=new_dictionary[i]
        letter=i




print(f"most frequent character {letter}:{min_value}")



