# Задание 1
x = 27

def show():
    x = 17
    print(x)

show()
print(x)

# выведет 17 и 27
# в функции свой x = 17, а print(x) снаружи берет x = 27

# Задание 2
def total(*args):
    return sum(args)

print(total(17, 18, 19))

# Задание 3
def person(**kwargs):
    name = kwargs.get("name", "Гость")
    age = kwargs.get("age", 0)
    return name, age

print(person(name="Максим", age=18))

# Задание 4
def increase(x):
    return x + 2

def apply(func, value):
    return func(value)

print(apply(increase, 2))

# Задание 5
def countdown(n):
    if n == 0:
        return
    print(n)
    countdown(n - 1)

countdown(2)
