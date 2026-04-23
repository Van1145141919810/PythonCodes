from tabnanny import NannyNag
from types import NoneType

x = 1
y = x
x = 2
print(x)

print(y)
x = x + y
y = x - y
x = x - y
print(x)
print(y)

a = 1
b = 2
a, b = b, a
print(a)
print(b)

print(type(EnvironmentError))
print(bool(type(bool("2<-1"))))
