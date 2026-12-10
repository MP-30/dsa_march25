nums = [1,2,5,2,3]
target = 2
def solve(nums, target):
    nums = sorted(nums)
    result = []
    def helper(idx):
        if idx == len(nums):
            return
        if nums[idx] == target:
            result.append(idx)
        return helper(idx + 1)
    helper(0)
    return result



print(solve(nums, target))