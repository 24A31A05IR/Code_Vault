class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        dictt = {}
        for i,val in enumerate(nums):
            dictt[val] = i
        for old,new in operations:
            i = dictt.pop(old)
            nums[i] = new
            dictt[new] = i
        return nums        


        