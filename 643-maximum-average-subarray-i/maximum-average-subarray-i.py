class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        l,r=0,len(nums[:k])-1
        total=0
        cursum = sum(nums[:k])
        max_sub_avg = cursum/k 

        while r<len(nums)-1:
            cursum-=nums[l]
            cursum+=nums[r+1]
            max_sub_avg=max(max_sub_avg,cursum/k)
            l+=1
            r+=1
        return max_sub_avg

        