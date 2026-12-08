greeting = "hello"

def greet(name):

    global message  
    message = f"{greeting}, {name}"

    print(message)


greet('bob')
print(message)  


message = f"{greeting}, student!"
print(message)