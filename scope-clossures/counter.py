def make_counter(start, step):
    count = start

    def counter():
        nonlocal count
        count = count + step
        return count
    
    return counter

c = make_counter(10, 5)

print(c())
print(c())

d = make_counter(0, 2)

print(d())
print(c())