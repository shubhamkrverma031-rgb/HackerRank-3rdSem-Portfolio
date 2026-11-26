def matchingStrings(strings, queries):
    """Count the frequency of each query string in the input list."""
    frequency = {}

    for value in strings:
        frequency[value] = frequency.get(value, 0) + 1

    return [frequency.get(query, 0) for query in queries]


if __name__ == "__main__":
    strings_count = int(input().strip())
    strings = [input().strip() for _ in range(strings_count)]
    queries_count = int(input().strip())
    queries = [input().strip() for _ in range(queries_count)]
    print("\n".join(map(str, matchingStrings(strings, queries))))
