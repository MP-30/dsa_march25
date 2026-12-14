def solve(time):
    freq = {}
    for i in time:
        freq[i % 60] = freq.get((i % 60), 0) +1
    result = 0
    result1 = 0
    for i ,j in freq.items():
        new_key = 60 - i
        print(f"new key is {new_key}")
        if  i == 0 or i == new_key:
            result += (j*(j -1))//2
            print(f"this is result {result}")
        elif new_key in freq.keys():
            print('---')
            result1 += j * freq[new_key]
            print(f"this is result1 {result1}")
    result += result1 //2
    print(freq)
    return result

time = [30,20,150,100,40]
print(solve(time))