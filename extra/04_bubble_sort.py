'''
bubble sort
'''
arr = [13, 32, 26, 35, 10]
def solve(arr):
    for i in range(len(arr)-1):
        for j in range(len(arr)-1-i):
            if arr[j] > arr[j +1]:
                arr[j], arr[j+1]= arr[j+1], arr[j]

    return arr

print(solve(arr))