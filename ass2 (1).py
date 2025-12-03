def fibonacci_series(n):
    a, b = 0, 1
    series = []

    for _ in range(n):
        series.append(a)
        a, b = b, a + b

    return series

print("Fibonacci series of 8 terms:", fibonacci_series(8))
