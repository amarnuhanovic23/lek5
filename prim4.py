def greet(name):
    message = f"{greeting}, {name}"
    print(message)

greet('bob')

#if you try to print message outside of function it errors becouse it is a local variable.