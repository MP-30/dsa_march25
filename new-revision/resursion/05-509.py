def findAthFibonacci(A):
    if A == 0:
        return A
    elif A == 1 or A == 2:
        return 1
    else:
        fibo = [0,1,1]
        iterr = 3
        while iterr <= A:
            fibo.append(fibo[-1] + fibo[-2])

            iterr +=1
        return fibo[-1]


print(findAthFibonacci(2))