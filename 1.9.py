def bubble_sort_optimized(arr):
    arr = arr.copy()
    n = len(arr)
    iterations = 0

    for i in range(n - 1):
        swapped = False
        iterations += 1

        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return (arr, iterations)

print(bubble_sort_optimized([1, 2, 3, 4, 5]))
