total = 100  

def calculate():
    total = 50

    print("Inside function:", total)

    def update():
        nonlocal total
        total = total + 25
        print("Inside nested function:", total)

    update()
    print("After update:", total)


calculate()
print("Global total:", total)