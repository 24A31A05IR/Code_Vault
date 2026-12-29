class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n = len(nums)
        i = 0

        while i < n:
            correctIdx = nums[i] - 1

            if nums[i] > 0 and nums[i] <= n and nums[i] != nums[correctIdx]:
                nums[i], nums[correctIdx] = nums[correctIdx], nums[i]
            else:
                i += 1
        
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
        
        return n + 1