class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)

        values = set()
        for i in range(n):
            if s[i] == s[n-i-1]:
                values.add(i)

        if len(values) != 0:
            return min(values)
        else:
            return -1

s = "abcacbd"
s = "abcdab"
obj = Solution().firstMatchingIndex(s)
print(obj)