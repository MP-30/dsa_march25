'''
Find the smallest number that can be formed by rearranging the digits of the given number
in an array. Return the smallest number in the form an array.
'''
A = [6,3,4,2,7,2,1]
a1 = [1,2,2,3,4,6,7]
B = [4,2,7,3,9,0]
b1 = [0,2,3,4,7,9]
def solve(arr):
    freq = {}
    result = []
    for i in arr:
        freq[i] = freq.get(i,0) +1
    for j in range(0,10):
        for k in range(freq.get(j,0)):
            result.append(j)
    return result

print(solve(A))
