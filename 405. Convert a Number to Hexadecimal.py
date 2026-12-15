class Solution:
    def toHex(self, num: int) -> str:

        if num == 0:
            return "0"
        
        hex_chars = "0123456789abcdef"
        result = ""
        
        if num < 0:
            num = num + 4294967296
        while num > 0:
            result = hex_chars[num % 16] + result
            num //= 16
        
        return result


num = -1

obj = Solution().toHex(num)

print(obj)
