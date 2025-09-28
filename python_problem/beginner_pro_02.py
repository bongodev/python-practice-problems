#Problem-2: Count Vowels in a Sentence

input_string="Data Science is awesome"
lower_case_string=input_string.lower()
cnt=0
for i in lower_case_string:
    if i=='a' or i=='e' or i=='i' or i=='o' or i=='u':
        cnt+=1

print(cnt)
