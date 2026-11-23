g = (x for x in range(1, 5))
print(list(g))

def announce(func):
    def wrapper():
        result = func()
        print("Внимание")
        return result
    return wrapper

@announce
def hello():
    print("Привет!")

hello()
