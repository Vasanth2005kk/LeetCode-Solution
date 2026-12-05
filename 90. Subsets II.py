
class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        nums.sort()

        length = len(nums)
        values = [[]]

        for i in range(1, 2 ** length):
            current = []

            for j in range(length):
                if i & (1 << j):
                    current.append(nums[j])

            if current not in values:
                values.append(current)

        return values

nums = [1, 2, 3]

obj = Solution().subsetsWithDup(nums)
print(obj)
