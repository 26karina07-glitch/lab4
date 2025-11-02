line = input("Введіть рядок: ")

words = line.split()

min_word = words[0]
min_len = len(min_word)

for w in words:
    if len(w) < min_len:
        min_len = len(w)
        min_word = w

print(min_word, min_len)

