def fibonacci(n):
    a, b=0, 1
    for i in range(n):
        yield a
        a,b=b,a+b

for x in fibonacci(5):
    print(x)

    # decorator , generator, list comprehension----> odd numbers and their squares,,  