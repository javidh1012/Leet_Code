class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        max_w=0
        max_zeros=0
        l=0
        for r in range(len(nums)):
            if nums[r]==0:
                max_zeros+=1
            while max_zeros > k:
                if nums[l]==0:
                    max_zeros-=1
                l+=1
            max_w = max(max_w,r-l+1)
        return max_w



        