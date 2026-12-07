class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        res = [1]*len(nums)
        prev=1
        for i in range(len(nums)):
            res[i] = prev
            prev *= nums[i]
        pos=1
        for i in range(len(nums)-1,-1,-1):
            res[i] *= pos
            pos *= nums[i]
        return res
        # prefix = []
        # for i in range(len(nums)):
        #     if i > 0:
        #         prefix.append(prefix[-1] * nums[i-1])
        #     else:
        #         prefix.append(1)
        # suffix = [1] * len(nums)
        # for i in range(len(nums)-2,-1,-1):
        #     suffix[i] = suffix[i+1] * nums[i+1]
        # return [prefix[i]*suffix[i] for i in range(len(prefix))]


        