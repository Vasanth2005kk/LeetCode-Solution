class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        
        length = len(nums)
        minValue =  1000000
        index = 0
        fsumValue = 0
        lsumValue = sum(nums)

        count = 1 
        
        for i in range(length-1):
            fsumValue += nums[i]
            lsumValue -= nums[i]
            value = abs( (fsumValue//count) - (lsumValue//(length-count)) )
            # print(fsumValue,lsumValue,value)
            if minValue > value:
                minValue = value
                index = i
            count +=1

        if minValue > (fsumValue+nums[-1])//length:
            index = length - 1

        return index



nums = [2, 5, 3, 9, 5, 3]

obj = Solution().minimumAverageDifference(nums)
print(obj)