class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
            dictt = {}
            need = 0
            for i,val in enumerate(nums):
                need = target - val
                if need in dictt:
                    return [dictt[need] , i]
                dictt[val] = i     



        