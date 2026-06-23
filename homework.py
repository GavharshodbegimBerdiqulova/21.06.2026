# String48
# Probel bilan ajratilgan o‘zbekcha so‘zlardan iborat satr berilgan. Har bir so‘zning birinchi harfi bilan bir xil bo‘lgan harflarni . bilan almashtiruvchi programma tuzilsin.

s = input()
words = s.split()
result = []

for word in words:
    first = word[0]
    new_word = first

    for ch in word[1:]:
        if ch == first:
            new_word += '.'
        else:
            new_word += ch

    result.append(new_word)

print(' '.join(result))


# String49
# Probel bilan ajratilgan o‘zbekcha so‘zlardan iborat satr berilgan. Har bir so‘zning oxirgi harfi bilan bir xil bo‘lgan harflarni . bilan almashtiruvchi programma tuzilsin.

s = input()

words = s.split()
result = []

for word in words:
    last = word[-1]
    new_word = ""

    for ch in word:
        if ch == last:
            new_word += '.'
        else:
            new_word += ch

    result.append(new_word)

print(' '.join(result))


# String50
# Probel bilan ajratilgan o‘zbekcha so‘zlardan iborat satr berilgan. So‘zlar orasida probel bir nechta bo‘lishi mumkin. Satrdagi ortiqcha probellarni olib tashlab, satrni teskari tartibda chiqaruvchi programma tuzilsin.

s = input()

words = s.split()
words.reverse()

print(' '.join(words))


# String51
# Probel bilan ajratilgan va katta harflar bilan terilgan o‘zbekcha so‘zlardan iborat satr berilgan. Satrdagi so‘zlarni alifbo tartibida bitta probel bilan ajratilgan holda chiqaruvchi programma tuzilsin.

s = input()

words = s.split()
words.sort()

print(' '.join(words))


# String52
# Probel bilan ajratilgan o‘zbekcha so‘zlardan iborat satr berilgan. Satrdagi har bir so‘zning birinchi harfini katta harf bilan almashtiruvchi programma tuzilsin.

s = input()

words = s.split()

for i in range(len(words)):
    words[i] = words[i].capitalize()

print(' '.join(words))


# String53
# Satr berilgan. Satrdagi tinish belgilar sonini chiqaruvchi programma tuzilsin.

s = input()
count = 0

for ch in s:
    if ch in ".,!?;:-":
        count += 1

print(count)


# String54
# Probel bilan ajratilgan o‘zbekcha so‘zlardan iborat satr berilgan. Satrdagi katta harflar sonini chiqaruvchi programma tuzilsin.

s = input()
count = 0

for ch in s:
    if ch.isupper():
        count += 1

print(count)


# String55
# Probel bilan ajratilgan o‘zbekcha so‘zlardan iborat satr berilgan. Satrdagi eng uzun so‘zni chiqaruvchi programma tuzilsin. Agar eng uzunlari bir nechta bo‘lsa, faqat birinchisi chiqarilsin.

s = input()
words = s.split()
longest = words[0]

for word in words:
    if len(word) > len(longest):
        longest = word

print(longest)


# String56
# Probel bilan ajratilgan o‘zbekcha so‘zlardan iborat satr berilgan. Satrdagi eng qisqa so‘zni chiqaruvchi programma tuzilsin. Agar eng qisqalari bir nechta bo‘lsa, faqat oxirgisi chiqarilsin.

s = input()
words = s.split()
shortest = words[0]

for word in words:
    if len(word) <= len(shortest):
        shortest = word

print(shortest)


# String57
# Satr berilgan. Satrdagi ortiqcha probellarni olib tashlovchi programma tuzilsin.

s = input()
words = s.split()

print(' '.join(words))
