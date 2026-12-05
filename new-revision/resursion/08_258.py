def addDigits(A):
    def helper(n):
        if n == 0:
            return 0
        return (n % 10) + helper(n // 10)
    result = helper(A)
    if result < 10:
        return result
    else:
        return addDigits(result)

print(addDigits(38))