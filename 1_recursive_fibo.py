# Recursive approach to find Fibonacci numbers

def fibonacci_recursive(n):
    if n <= 1:
        return n
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

# Driver code
n = int(input("Enter the number of terms: "))
print("Fibonacci sequence using recursion:")
for i in range(n):
    print(fibonacci_recursive(i), end=" ")


# Non-recursive (iterative) approach to find Fibonacci numbers

def fibonacci_non_recursive(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    fib_series = [0, 1]
    for i in range(2, n):
        fib_series.append(fib_series[i - 1] + fib_series[i - 2])
    return fib_series

# Driver code
n = int(input("\nEnter the number of terms: "))
print("Fibonacci sequence using iteration:")
print(*fibonacci_non_recursive(n))

