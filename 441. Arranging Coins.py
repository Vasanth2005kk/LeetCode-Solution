class Solution:
    def arrangeCoins(self, n: int) -> int:
        rows = 0
        count = 1

        while n >= count:
            n -= count
            rows += 1
            count += 1

        return rows


n = 5
obj = Solution().arrangeCoins(n)
print(obj)
