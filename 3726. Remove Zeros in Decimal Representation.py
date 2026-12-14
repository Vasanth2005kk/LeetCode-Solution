class Solution:
    def removeZeros(self, n: int) -> int:

        positive = ''

        for i in str(n):
            if i != "0":
                positive += i

        return int(positive)

n = 1020030
obj = Solution().removeZeros(n)

print(obj)