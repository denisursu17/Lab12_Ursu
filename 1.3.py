def process_requests(requests):
    queue = requests.copy()
    processed = []

    while queue:
        processed.append(queue.pop(0))

    return processed


print(process_requests(["заявка1", "заявка2", "заявка3"]))
