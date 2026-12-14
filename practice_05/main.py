class Pet:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def grow(self, amount):
        self.age += amount
        return self.age


a = Pet("Барсик", 21)
b = Pet("Мурка", 18)

print(a.name, a.age)
print(b.name, b.age)
print(a.grow(1))
print(a.age, b.age)
