a = ["apel", "jeruk", "ceri", "durian", "apel"]

print(len(a))          # Output: 5
print(a[2])         # Output: "ceri"
print(a[1:4])       # Output: ["jeruk", "ceri", "durian"]

a.append("sirsak") 
print(a)           # Output: ["apel", "jeruk", "ceri", "durian", "apel", "sirsak"]

a[2] = "manggis"
print(a)           # Output: ["apel", "jeruk", "manggis", "durian", "apel", "sirsak"]

a.insert(3, "semangka")
print(a)           # Output: ["apel", "jeruk", "manggis", "semangka", "durian", "apel", "sirsak"]

a.pop(3)
print(a)           # Output: ["apel", "jeruk", "manggis", "durian", "apel", "sirsak"]

b = ["strawberry", "Blueberry"]
print(a)
a.extend(b)
print(a)           # Output: ["apel", "jeruk", "manggis", "durian", "apel", "sirsak", "strawberry", "Blueberry"]

print(a)
a.sort()
print(a)           # Output: ['Blueberry', 'apel', 'apel', 'durian', 'jeruk', 'manggis', 'sirsak', 'strawberry']

