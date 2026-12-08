greeting = "hello"

name = "bob"

def greet(name):

    global greeting 
    greeting = "bye"

    name = "alice"

    message = f"{greeting}, {name}"
    print(message)

greet()

print(greeting)

print(name)

