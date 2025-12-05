def fibonacci(n):
    if n == 0 or n == 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

x = int(input("enter a number"))
for i in range(x):
    print(fibonacci(i))