from typing import List

class Solution:
    def decimalRepresentation(self, n: int) -> List[int]:
        output = []
        power = 1
        for i in str(n)[::-1]:
            value = int(i)*power
            if value != 0:
                output.append(value)
            power *= 10

        return output[::-1]
        


n = 537
obj = Solution().decimalRepresentation(n)

print(obj)