def binary_search_steps(arr, target):
    left = 0
    right = len(arr) - 1
    steps = []

    while left <= right:
        mid = (left + right) // 2
        steps.append(mid)

        if arr[mid] == target:
            return (steps, mid)

        elif arr[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return (steps, -1)

print(binary_search_steps([10, 20, 30], 10))