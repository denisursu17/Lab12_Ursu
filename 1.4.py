def stack_size(stack):
    temp = []
    count = 0

    while stack:
        temp.append(stack.pop())
        count += 1

    while temp:
        stack.append(temp.pop())

    return count


s = [1, 2, 3, 4, 5]
print(stack_size(s))
print(s)