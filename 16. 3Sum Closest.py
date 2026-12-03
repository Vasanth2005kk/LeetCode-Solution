class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:

        nums.sort()
        closest = nums[0] + nums[1] + nums[2]
        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1
            
            while left < right:
                ans = nums[i] + nums[left] + nums[right]
                if abs(ans - target) < abs(closest - target):
                    closest = ans
                if ans < target:
                    left += 1
                elif ans > target:
                    right -= 1
                else:
                    return ans

        return closest

nums = [-1,2,1,-4]
target = 1

obj = Solution().threeSumClosest(nums,target)

print(obj)