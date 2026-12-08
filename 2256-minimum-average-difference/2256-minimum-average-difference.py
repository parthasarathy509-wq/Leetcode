class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        s = sum(nums)
        best = 10**18
        ret = None
        cur = 0
        for i in range(len(nums)):
            cur += nums[i]
            val = abs(cur//(i+1) - (0 if i+1 == len(nums) else (s-cur)//(len(nums)-i-1)))
            if val < best:
                best = val
                ret = i
            #print(val)
        return ret