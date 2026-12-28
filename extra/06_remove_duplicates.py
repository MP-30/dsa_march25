'''
Use insertion order dictionary for deduplication( O(n) average time/space). Track
the largest and second-largest distinct values in one traversal (O(n) time, O(1) extra space).
'''


def deduplicate(value):
    first = second = float('-inf')
    for x in value:
        if x > first:
            second = first
            first = x
        elif x > second and x < first:
            second = x
    return (
        None if first == float('-inf') else first,
        None if second == float('-inf') else second,
    )


print(deduplicate([3, 1, 3, 2, 1]))
print(deduplicate([ 1,1,1]))