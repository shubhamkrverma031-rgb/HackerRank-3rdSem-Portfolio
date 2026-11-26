from importlib.util import module_from_spec, spec_from_file_location


def load_module(name, path):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


diagonal = load_module("diagonal", "Diagonal-Difference/solution.py")
dynamic = load_module("dynamic", "Dynamic-Array/solution.py")
time_conversion = load_module("time_conversion", "Time-Conversion/solution.py")
triplets = load_module("triplets", "Compare-the-Triplets/solution.py")
sparse = load_module("sparse", "Sparse-Arrays/solution.py")


assert diagonal.diagonalDifference([[1, 2, 3], [4, 5, 6], [9, 8, 9]]) == 2
assert dynamic.dynamicArray(
    2,
    [
        [1, 0, 5],
        [1, 1, 7],
        [1, 0, 3],
        [2, 1, 0],
        [2, 1, 1],
    ],
) == [7, 3]
assert time_conversion.timeConversion("07:05:45PM") == "19:05:45"
assert time_conversion.timeConversion("12:01:00AM") == "00:01:00"
assert triplets.compareTriplets([17, 28, 30], [99, 16, 8]) == [2, 1]
assert sparse.matchingStrings(["aba", "baba", "aba", "xzxb"], ["aba", "xzxb", "ab"]) == [2, 1, 0]

print("All 5 HackerRank solution tests passed.")
