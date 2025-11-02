text = input("Введіть рядок: ")
count = 0
in_word = 0   
length = 0

for letter in text:
    if ('a' <=letter<= 'z') or ('A' <=letter<= 'Z'):
        in_word = 1
        length += 1
    else:
        count += (in_word and length > 1)
        in_word = 0
        length = 0

count += (in_word and length > 1)  
print(count)

