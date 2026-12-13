nums = [8, 9, 5, 6, 5, 5]
target = 5
def solve(nums, target):
    def helper(idx):
        if idx == len(nums):
            return
        if nums[idx] == target:
            return idx
        return helper(idx +1)
    def helper2(idz):
        if idz == first:
            return first
        if nums[idz] == target:
            return idz
        return helper2(idz -1)

    first = helper(0)
    if first == None:
        return [-1,-1]
    else:
        second = helper2(len(nums)-1)

    return [first, second]

print(solve(nums, target))