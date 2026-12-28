def character_frequency(ss):
    result = {}
    for i in ss:
        result[i] = result.get(i,0) +1
    return result



# print(character_frequency("ssssaabbc"))

def solve(nums, target):
    seen = {}
    for i, value in enumerate(nums):
        if target -value in seen:
            return (seen(target - value), i)
        seen[value] = i
    return []
