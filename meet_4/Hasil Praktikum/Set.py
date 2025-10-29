a = {"apel", "jeruk", "mangga", "ceri", "mangga"}

print(a)
print(len(a))

a = {"apel", "jeruk", "ceri", "durian"}

print(len(a))

print("==============")

setA = {"apel", "jeruk", "ceri", "durian"}

for item in setA:
    print(item)


setA = {"apel", "jeruk", "ceri", "durian"}

print("jeruk" in setA)
print("pisang" in setA)

##############################
print("==============")
a = {"apel", "jeruk", "ceri", "durian"}
a.add("semangka")

print(a)

a = {"apel", "jeruk", "ceri", "durian"}
b = {"strawberry", "blueberry"}

a.update(b)

print(a)

##############################
print("==============")


a = {"apel", "jeruk", "ceri", "durian"}
b = {"strawberry", "blueberry", "apel"}

c = a.union(b)

print(c)

##############################
print("==============")

a = {"apel", "jeruk", "ceri", "durian"}
b = {"strawberry", "blueberry", "apel", "jeruk"}

a.intersection_update(b)

print(a)


a = {"apel", "jeruk", "ceri", "durian"}
b = {"strawberry", "blueberry", "apel", "jeruk"}

c = a.intersection(b)

print(c)


##############################
print("==============")

a = {"apel", "jeruk", "ceri", "durian"}
b = {"strawberry", "blueberry", "apel", "jeruk"}

a.symmetric_difference_update(b)

print(a)

a = {"apel", "jeruk", "ceri", "durian"}
b = {"strawberry", "blueberry", "apel", "jeruk"}

c = a.symmetric_difference(b)

print(c)

##############################
print("==============")

a = {"apel", "jeruk", "ceri", "durian"}
b = ["strawberry", "blueberry"]

a.update(b)
print(a)

a = {"apel", "jeruk", "ceri", "durian"}
b = ("strawberry", "blueberry")

a.update(b)
print(a)

##############################
print("==============")

a = {"apel", "jeruk", "ceri", "durian"}

a.pop()

print(a)

a = {"apel", "jeruk", "ceri", "durian"}

a.clear()

print(a)

##############################
print("==============")