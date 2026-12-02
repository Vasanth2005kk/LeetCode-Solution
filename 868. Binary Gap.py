class Solution:
    def binaryGap(self, n: int) -> int:
        Binary = bin(n).lstrip("0b")
        # print(Binary)

        Chack = [1]
        maxValue = 0
        for i in range(1,len(Binary)):
            if Binary[i] ==  "1":
                Chack.append(i+1)
                if Chack:
                    Cal = (i+1) - (Chack[-2])
                    if maxValue < Cal:
                        maxValue = Cal

        return maxValue
            

n = 137
obj = Solution().binaryGap(n)

print(obj)