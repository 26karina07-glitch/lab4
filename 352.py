text = input("Введіть рядок: ")
symbol = input("Введіть символ: ")
k=0
for letter in text:
    if letter == symbol:
        k += 1

print(k)
