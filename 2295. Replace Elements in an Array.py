
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:

        dic = {}

        for i in range(len(nums)):
            dic[nums[i]] = i

        for old, new in operations:
            index = dic[old]

            nums[index] = new

            dic[new] = index
            dic.pop(old)

        return nums


nums = [1]
operations = [[1,2],[2,3],[3,1000000],[1000000,1]]


obj = Solution().arrayChange(nums,operations)

print(obj)