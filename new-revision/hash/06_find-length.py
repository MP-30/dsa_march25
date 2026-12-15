'''
Given a string s, find the length of the longest substring without
repeating character.
'''
from colorsys import rgb_to_hls


def solve_n3(s):
    freq = {}
    longest = 0
    for i in range(len(s)):
        for j in range(i,len(s)):
            value = s[i:j+1]
            if len(value) == len(set(value)):
                freq[value] = freq.get(value,0) +1
    for k in freq:
        longest = max(longest, len(k))
    return(longest)


def solve(s):
    seen = set()
    left = 0
    longest = 0
    for right in range(0,len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left +=1
        seen.add(s[right])
        longest = max(longest, right-left +1)
    return longest


s = "abcabcbb"
print(solve(s))