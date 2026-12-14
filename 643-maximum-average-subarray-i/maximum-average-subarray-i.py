class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        max_avg = 0 
        l,r = 0,0
        total = 0
        while r<k:
            total += nums[r]
            r+=1

        max_avg = total/k

        while r<len(nums):
            total-=nums[l]
            total+=nums[r]
            l+=1
            r+=1
            max_avg = max(max_avg,total/k)
        return max_avg
        