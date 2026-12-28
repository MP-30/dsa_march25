def remove_duplicates(arr):
    seen = set()
    result = []
    for i in arr:
        if i not in seen:
            seen.add(i)
            result.append(i)
    return result

print(remove_duplicates([3, 1, 3, 2, 1]) == [3, 1, 2])



# assert remove_duplicates([3, 1, 3, 2, 1]) == [3, 1, 2]
# assert list(dict.fromkeys([3, 1, 3, 2, 1])) == [3, 1, 2]