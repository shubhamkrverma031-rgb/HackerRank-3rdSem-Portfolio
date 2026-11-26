def compareTriplets(a, b):
    """Compare corresponding scores and return Alice and Bob's totals."""
    alice = 0
    bob = 0

    for alice_score, bob_score in zip(a, b):
        if alice_score > bob_score:
            alice += 1
        elif alice_score < bob_score:
            bob += 1

    return [alice, bob]


if __name__ == "__main__":
    alice = list(map(int, input().rstrip().split()))
    bob = list(map(int, input().rstrip().split()))
    print(*compareTriplets(alice, bob))
