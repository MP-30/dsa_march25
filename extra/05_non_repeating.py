'''
count frequencies then return the first character with count one.
if no such character exists return none. o(n) time , o(k) space
'''

def first_unique_char(value):
    freq = {}
    for i in value:
        freq[i] = freq.get(i,0) +1
    for j,k in freq.items():
        if k == 1:
            return j
    return None


print(first_unique_char("leetcode"))
# first_unique_char("leetcode") == "l"
# first_unique_char("loveleetcode") == "v"
# first_unique_char("aabbc") == "c"
# first_unique_char("abac") == "b"
# first_unique_char("abcdef") == "a"
# first_unique_char("aabb") is None
# first_unique_char("aaa") is None
# first_unique_char("") is None
# first_unique_char("z") == "z"
# first_unique_char("aAb") == "a"
# print(first_unique_char("a a b") == "b")
