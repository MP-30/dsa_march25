'''
Given an array elements, find count of pairs(i,j) such that
(arr[i] +arr[j]) % m ==0
((arr[i]) % m + arr[j] % m ) %m == 0

2m -2

c(c-1)//2

(4,2), (4,2).. (2,4) , (2,4)


for 2 3-> (3,3)(3,3) --- (3,3)(3,3)
for 3 3-> (3,3)(3,3)(3,3) --- (3,3)(3,3)(3,3)



'''
a = [4,3,6,3,8,12]
after_mod = [4, 3, 0, 3, 2, 0]
freqency = {4: 1, 3: 2, 0: 2, 2: 1}
m = 6
def solve(a,m):
    freq = {}
    for nums in a:
        freq[nums % m] = freq.get((nums % m), 0) + 1
    print(freq)
    result = 0
    result1 = 0
    for i,j in freq.items():
        new_key = m - i
        if i == 0 or new_key == i:
            result += (j * (j -1)) // 2
        elif new_key in freq:
            result1 += (j * freq[new_key])
    result += result1 // 2
    return (result)


print(solve(a, m))

{4: 1, 3: 2, 0: 2, 2: 1}