class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left_sum=0
        right_sum=sum(nums)

        # for i in range(len(nums)):
        #     left_sum=sum(nums[:i])
        #     right_sum=sum(nums[i+1:])
        #     if left_sum == right_sum:
        #         return i
                
        # return -1

        for i,num in enumerate(nums):
            right_sum-=num
            if left_sum == right_sum:
                return i
            left_sum+=num
        return -1


        