def recursive_sum(n):
    return n if n <= 1 else n + recursive_sum(n - 1)

print("Sum of first 10 numbers is:", recursive_sum(10))
