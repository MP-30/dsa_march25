def solve(nums):
    freq = {}
    maxx = 0
    result = 0
    for i in nums:
        freq[i] = freq.get(i,0) +1
        maxx = max(maxx, freq[i])
    for j in freq.values():
        if j == maxx:
            result += maxx
    print(result)

nums = [1,2,2,3,1,4]
print(solve(nums))