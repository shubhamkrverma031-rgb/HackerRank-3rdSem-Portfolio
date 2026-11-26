def diagonalDifference(arr):
    """Return the absolute difference between the primary and secondary diagonals."""
    n = len(arr)
    primary = 0
    secondary = 0

    for i in range(n):
        primary += arr[i][i]
        secondary += arr[i][n - 1 - i]

    return abs(primary - secondary)


if __name__ == "__main__":
    n = int(input().strip())
    matrix = []
    for _ in range(n):
        matrix.append(list(map(int, input().rstrip().split())))
    print(diagonalDifference(matrix))
