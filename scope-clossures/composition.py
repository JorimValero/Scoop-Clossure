def compose(f, g):
    def result(x):
        return f(g(x))
    return result


def add5(x):
    return x + 5


def double(x):
    return x * 2


answer = compose(add5, double)(3)

print(answer)