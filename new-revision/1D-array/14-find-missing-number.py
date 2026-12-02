'''
Find the missing natural number
'''
ar1 = [3,-2,1,2,7]
ar2 = [-9,2,6,9,8,13]
ar3 = [1,2,3,4,5]
def solve(ar):
    base = {}
    for i in range(1,len(ar)+1):
        base[i] = 0
    for j in ar:
        if j >0 and j < len(ar) +1:
            base[j] +=1
    for k,l in base.items():
        if l == 0:
            return k
    else:
        return len(ar)+1

print(solve(ar1))