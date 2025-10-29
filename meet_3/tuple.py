a = ("apel", "jeruk", "ceri", "durian", "apel")

print(len(a))          # Output: 5
print(a[3])         # Output: "durian"
print(a[1:4])       # Output: ("jeruk", "ceri", "durian")

a = ("apel", "jeruk", "ceri", "durian", "apel")
x = list(a)
x[2] = "melon"
a = tuple(x)
print(a)           # Output: ("apel", "jeruk", "melon", "durian", "apel")

a = ("apel", "jeruk", "ceri", "durian", "apel")
x = list(a)
x.insert(2, "melon")
a = tuple(x)
print(a)           # Output: ("apel", "jeruk", "melon", "ceri", "durian", "apel")

a = ("apel", "jeruk", "ceri", "durian", "apel")
x = list(a)
x.pop(2)
a = tuple(x)
print(a)           # Output: ("apel", "jeruk", "ceri", "durian", "apel")

buah = ("apel", "belimbing", "ceri" "duria")