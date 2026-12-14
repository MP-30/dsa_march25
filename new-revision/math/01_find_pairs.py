'''
Given an array elements, find count of pairs(i,j) such that
(arr[i] +arr[j]) % m ==0
'''
a = [4,3,6,3,8,12]
m = 6
def solve(a,m):
    start = 0
    result = []
    modules_arr = []
    while start < len(a)-1:
        for i in range(start+1, len(a)):
            if (a[start] + a[i]) % m == 0:
                result.append((a[start], a[i]))
        start +=1
    # for i in range(len(a)):
    #     modules_arr.insert(i,a[i]% m )
    # print(modules_arr)
    return result


print(solve(a, m))