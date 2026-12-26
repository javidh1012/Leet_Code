class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        l,max_w,zeros=0,0,0

        for r in range(len(nums)):
            if nums[r] == 0:
                zeros+=1
            while zeros > 1:
                if nums[l]==0:
                    zeros-=1
                l+=1
            max_w=max(max_w,r-l)
        return max_w
        