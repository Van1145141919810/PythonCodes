a = 1
b = a
c = b
a, d = c + 1, b + 2
a += 1
print(id(a))
print(id(d))
print(a, d)
