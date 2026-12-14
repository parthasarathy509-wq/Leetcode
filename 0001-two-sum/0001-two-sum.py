class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        di={}
        for i,n in enumerate(nums):
            miss=target-n
            if n in di:
                return [di[n],i]
            di[miss]=i

        