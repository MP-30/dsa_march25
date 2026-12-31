'''
n elements array, sort it in nLog(n)
'''
def merge(left, right):
    result = []
    j = i = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i +=1
        else:
            result.append(right[j])
            j +=1
    while i < len(left):
        result.append(left[i])
        i +=1
    while j < len(right):
        result.append(right[j])
        j +=1
    return result

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) //2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)
print(merge_sort([5, 2, 8, 1, 3, 2]))
