'''
Use hash map of seen values and indices. Check the complement before storing the
value. Average o(n) time and o(n) space.
'''

def two_sum(nums, target):
    seen = {}
    for i, value in enumerate(nums):
        if (target - value) in seen:
            return (seen[target-value], i)
        seen[value] = i
    return []

print(two_sum([2, 7, 11, 15], 9))

# assert two_sum([2, 7, 11, 15], 9) == [0, 1]
# assert two_sum([3, 3], 6) == [0, 1]
# assert two_sum([], 5) == []