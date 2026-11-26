def dynamicArray(n, queries):
    """Execute Dynamic Array queries and return answers for type-2 operations."""
    sequences = [[] for _ in range(n)]
    last_answer = 0
    answers = []

    for query in queries:
        query_type, x, y = query
        index = (x ^ last_answer) % n

        if query_type == 1:
            sequences[index].append(y)
        else:
            sequence = sequences[index]
            last_answer = sequence[y % len(sequence)]
            answers.append(last_answer)

    return answers


if __name__ == "__main__":
    first_multiple_input = input().rstrip().split()
    n = int(first_multiple_input[0])
    q = int(first_multiple_input[1])
    queries = []

    for _ in range(q):
        queries.append(list(map(int, input().rstrip().split())))

    print("\n".join(map(str, dynamicArray(n, queries))))
