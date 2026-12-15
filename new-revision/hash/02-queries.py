'''
Given n elemetns and q queries, find the frequency of the
elemetns provided in a query.
'''

def query_frequencies(arr, queries):
    freq = {}
    result = []
    for i in arr:
        freq[i] = freq.get(i,0) +1
    for j in queries:
        result.append(freq.get(j,0))
    return result

arr = [2, 5, 9, 2, 8, 5, 2]
queries = [2, 5, 10, 9]
print(query_frequencies(arr, queries))

test_cases = [
    # 1. Standard case (includes a query element absent from arr)
    {
        "arr": [2, 5, 9, 2, 8, 5, 2],
        "queries": [2, 5, 10, 9],
        "expected": [3, 2, 0, 1],
    },
    # 2. Negative numbers and zeros
    {
        "arr": [-1, 0, -1, 4, 0, 0, -5],
        "queries": [0, -1, -5, 3],
        "expected": [3, 2, 1, 0],
    },
    # 3. All elements identical + duplicate queries
    {
        "arr": [7, 7, 7, 7],
        "queries": [7, 1, 7],
        "expected": [4, 0, 4],
    },
    # 4. Single-element array
    {
        "arr": [42],
        "queries": [10, 20, 42],
        "expected": [0, 0, 1],
    },
    # 5. Large values (verifies hash map works where index-array fails)
    {
        "arr": [1000000000, -1000000000, 1000000000],
        "queries": [1000000000, -1000000000, 0],
        "expected": [2, 1, 0],
    },
]

for i, tc in enumerate(test_cases, 1):
    result = query_frequencies(tc["arr"], tc["queries"])
    assert result == tc["expected"], f"Case {i} failed: got {result}"
print("All test cases passed.")