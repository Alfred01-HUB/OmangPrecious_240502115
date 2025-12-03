def linear_search(arr, target):
    for i, value in enumerate(arr):
        if value == target:
            return i
    return -1


def binary_search(arr, target):
    low, high = 0, len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


# Test
arr = [2, 5, 7, 10, 14, 20]
target = 10

res1 = linear_search(arr, target)
print(f"Linear search -> index: {res1}" if res1 != -1 else "Not found")

res2 = binary_search(arr, target)
print(f"Binary search -> index: {res2}" if res2 != -1 else "Not found")
