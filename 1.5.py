def simple_priority_queue(tasks):
    tasks.sort(key=lambda x: x[0])

    result = []

    for priority, name in tasks:
        result.append(name)

    return result


print(simple_priority_queue([(3, "taskC"), (1, "taskA"), (2, "taskB")]))
