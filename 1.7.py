def linear_search_count(arr, target):
    comparisons = 0

    for i in range(len(arr)):
        comparisons += 1

        if arr[i] == target:
            return (i, comparisons)

    return (-1, comparisons)


print(linear_search_count([10, 20, 30, 40, 50], 30))
