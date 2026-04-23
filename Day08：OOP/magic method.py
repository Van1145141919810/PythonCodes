class Person:
    def __del__(self):
        print('del is done.')


zs = Person()
ls = zs
del zs
del ls
print("END")
