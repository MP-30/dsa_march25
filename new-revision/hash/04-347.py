def solve(nums,k):
    freq = {}
    for i in nums:
        freq[i] = freq.get(i,0) +1


    sorted_nums = sorted(freq.keys(), key=lambda x: freq[x], reverse=True)
    return(sorted_nums[:k])
nums = [1,2,1,2,1,2,3,1,3,2]
k = 2

print(solve(nums,k))