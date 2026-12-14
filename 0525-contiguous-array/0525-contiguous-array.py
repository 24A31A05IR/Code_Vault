class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        ans = 0
        firstSeen = {}
        firstSeen[0] = -1
        currentSum = 0
        
        for i in range(len(nums)):
            currentSum += 1 if nums[i] == 1 else -1

            if currentSum in firstSeen:
                ans = max(ans, i - firstSeen[currentSum])
            else:
                firstSeen[currentSum] = i
        
        return ans