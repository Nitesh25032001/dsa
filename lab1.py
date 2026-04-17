# factorial recursive
def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial_recursive(n - 1)
n = 5
print("Factorial (recursive):", factorial_recursive(n))

#factorial iterative
def factorial_iterative(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
n = 5
print("Factorial (iterative):", factorial_iterative(n))




# fibonacci recursive
def fibonacci_recursive(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)
n = 7
print("Fibonacci (recursive):", end=" ")
for i in range(n):
    print(fibonacci_recursive(i), end=" ")
print()

# fibonacci iterative
def fibonacci_iterative(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()
n = 7
print("Fibonacci (iterative):", end=" ")
fibonacci_iterative(n)

#execution time

import time
start = time.time()
result = factorial_recursive(n)
end = time.time()

print("Factorial (recursive):", result)
print("Execution time:", end - start, "seconds")

print("Factorial (iterative):", result)
print("Execution time:", end - start, "seconds")



print("Fibonacci (recursive):", end=" ")
for i in range(n):
    print(fibonacci_recursive(i), end=" ")

end = time.time()

print("\nExecution time:", end - start, "seconds")


print("Fibonacci (iterative):", end=" ")
fibonacci_iterative(n)

end = time.time()

print("\nExecution time:", end - start, "seconds")

