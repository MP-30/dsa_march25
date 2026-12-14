def solve(a):
    seen = set()
    left = 0
    right = 0

    while right < len(a):
        while a[right] in seen:
            seen.remove(a[left])

a = "abcabcbb"
print(solve(a))