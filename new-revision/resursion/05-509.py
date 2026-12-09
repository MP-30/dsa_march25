from functools import lru_cache


@lru_cache
def findAthFibonacci(A):
    if A <= 1:
        return A
    return findAthFibonacci(A-1) + findAthFibonacci(A-2)


print(findAthFibonacci(641))