def fibonacci(n):
    a = 0
    b = 1

    for i in range(n):
        c = a + b
        a = b
        b = c

    return a

n = int(input("Enter a number: "))
print("Fibonacci number is:", fibonacci(n))