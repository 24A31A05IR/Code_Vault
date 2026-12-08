class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        ans = float('inf')
        sumx = sum(nums)
        left_sum = 0
        n = len(nums)
        result = 0

        for i in range(n):
            left_sum += nums[i]

            left_avg = left_sum // (i + 1)

            if i == n - 1:
                right_avg = 0
            else:
                right_avg = (sumx - left_sum) // (n - i - 1)

            diff = abs(left_avg - right_avg)

            if diff < ans:
                ans = diff
                result = i

        return result