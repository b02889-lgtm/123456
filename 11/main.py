def calculate_factorial(n):
    if n <= 1:
        return 1
    return n * calculate_factorial(n-1)
def print_fibonacci(count):
    a, b = 0, 1
    for _ in range(count):
        print(a, end=' ')
        a, b = b, a + b
numbers = [i**2 for i in range(10)]
result = sum(numbers)
print(f"Sum of squares: {result}")
print(f"Factorial of 5: {calculate_factorial(5)}")
print("Fibonacci sequence:")
print_fibonacci(10)
is_prime = lambda x: all(x % i != 0 for i in range(2, int(x**0.5) + 1)) if x > 1 else False
primes = [num for num in range(2, 30) if is_prime(num)]
print(f"Prime numbers less than 30: {primes}")
max_num = max(numbers + primes)
print(f"The maximum number in all collections: {max_num}")







