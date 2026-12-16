def solve(nums):
    maxx_set = 0
    unique = set()
    local_sum = 0
    left = 0
    for right in nums:
        while right in unique:
            unique.remove(nums[left])
            local_sum -= nums[left]
            left +=1
            maxx_set = max(maxx_set, local_sum)
        unique.add(right)
        local_sum += right
        maxx_set = max(maxx_set, local_sum)

    return maxx_set

nums = [5,2,1,2,5,2,1,2,5]
print(solve(nums))