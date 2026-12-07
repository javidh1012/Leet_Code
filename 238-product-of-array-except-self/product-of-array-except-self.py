class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix = []
        for i in range(len(nums)):
            if i > 0:
                prefix.append(prefix[-1] * nums[i-1])
            else:
                prefix.append(1)
        suffix = [1] * len(nums)
        for i in range(len(nums)-2,-1,-1):
            suffix[i] = suffix[i+1] * nums[i+1]
        return [prefix[i]*suffix[i] for i in range(len(prefix))]

# Replace slicing with a reverse pass to compute suffix products in linear time.
#Compute prefix and suffix products efficiently without division.

        