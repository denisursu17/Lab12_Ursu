def sort_even_numbers(numbers):
    evens = []

    for num in numbers:
        if num % 2 == 0:
            evens.append(num)

    n = len(evens)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if evens[j] < evens[min_index]:
                min_index = j

        evens[i], evens[min_index] = evens[min_index], evens[i]

    return evens

print(sort_even_numbers([10, 2, 6, 4]))