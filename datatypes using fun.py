a = 100

print(a)
print(type(a))
print(a.bit_length())
#print(a.to_bytes(2))

price = 125.6789

print(price)
print(type(price))
print(price.is_integer())
#print(price.as_integer_ratio())
#print(round(price, 2))
name = "python training"

print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())
print(name.swapcase())
print(name.replace("python", "AI"))
print(name.count("n"))
#print(name.startswith("python"))
#print(name.endswith("training"))
fruits = ["apple", "banana", "mango"]

fruits.append("orange")
print(fruits)

fruits.insert(1, "grapes")
print(fruits)

fruits.remove("banana")
print(fruits)

fruits.pop()
print(fruits)

fruits.sort()
print(fruits)

fruits.reverse()
print(fruits)

print(fruits.index("apple"))
print(fruits.count("apple"))

fruits.copy()
fruits.clear()

student = ("Rukmini", 22, "CSE", 85)

print(student)
print(type(student))
print(len(student))
print(student[0])
print(student[2])

#A set stores unique elements. It is mutable, unordered and doesnot allow duplicates

a = {10, 20, 30}
b = {30, 40, 50}

a.add(60)
print(a)

a.update([70, 80])
print(a)

a.remove(20)
print(a)

a.discard(100)
print(a)

print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b))

#boolean
a = 10
b = 20

print(a > b)
print(a < b)
print(bool(1))
print(bool(0))
print(type(True))

#COMPLEX
a = 10 + 5j

print(a)
print(type(a))
print(a.real)
print(a.imag)
print(a.conjugate())