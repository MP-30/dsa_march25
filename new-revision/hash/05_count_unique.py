'''
Given an array, return the count of unique numbers
'''
def solve(arr):
    freq = {}
    for i in arr:
        freq[i] = freq.get(i,0) +1
    return len(freq.keys())

arr = [2,2,2,1,1,3,3,3,3,4,4,4,4,4]
print(solve(arr))