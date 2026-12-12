class Solution:
    def findValidElements(self, nums: List[int]) -> List[int]:
        result = []
        for i in range(len(nums)):
            if (i == 0 or i == len(nums)-1 or nums[i] > max(nums[:i]) or nums[i] > max(nums[i+1:])):
                result.append(nums[i])
        return result