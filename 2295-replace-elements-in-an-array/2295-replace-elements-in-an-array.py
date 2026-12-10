class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {}
        for i in range(len(nums)):
            pos[nums[i]] = i
        for i, j in operations:
            x = pos[i]
            nums[x] = j
            pos[j] = x
        return nums