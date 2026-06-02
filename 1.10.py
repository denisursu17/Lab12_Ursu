def find_min_max(arr):
    minimum = arr[0]
    maximum = arr[0]

    for num in arr:
        if num < minimum:
            minimum = num

        if num > maximum:
            maximum = num

    return (minimum, maximum)

print(find_min_max([42, 52, 62]))