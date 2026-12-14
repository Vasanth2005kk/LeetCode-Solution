class Solution:
    def calculateScore(self, a: int, b: int) -> int:
        s1 = bin(a).count("1")
        s2 = bin(b).count("1")

        if s1 >= s2:
            value = s1*s2
        else:
            value = s2//s1

        # print(value)
        return value



a = 14
b = 6

a = 10
b = 12

obj = Solution().calculateScore(a,b)

print(obj)