class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # l,r=0,0
        # while r < len(nums):
        #     if nums[l] != 0:
        #         l+=1
        #     else:
        #         if nums[r] !=0:
        #             nums[l] = nums[r]
        #             nums[r] = 0
        #             l+=1
        #     r+=1
        # return nums
        l=0
        for r in range(len(nums)):
            if nums[r]:
                nums[l],nums[r] = nums[r],nums[l]
                l+=1
        return nums