def solve(fruits):
    freq = {}
    for i in fruits:
        freq[i] = freq.get(i, 0) +1
    sorted_scores = dict(sorted(freq.items(), key=lambda item: item[1], reverse=True))
    result = 0
    i = 0
    for j in sorted_scores.values():
        result += j
        i +=1
        if i == 2:
            break

    return result


fruits = [1,2,3,2,2]
print(solve(fruits))