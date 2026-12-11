class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        # nums.sort()
        # l,r=0,len(nums)-1
        # count=0
        # while l < r:
        #     if nums[l]+nums[r] == k:
        #         count+=1
        #         # nums.remove(nums[l])
        #         # nums.remove(nums[r])
        #     elif nums[l] + nums[r] < k:
        #         l+=1
        #     else:
        #         r-=1
        # return count
        nums.sort()
        l, r = 0, len(nums) - 1
        count = 0

        while l < r:
            if nums[l] + nums[r] == k:
                count += 1
                l += 1
                r -= 1
            elif nums[l] + nums[r] < k:
                l += 1
            else:
                r -= 1

        return count


#Maximize pairs summing to k using frequency counting or two pointers
#What happens to your pointers when the sum doesn't match k? Do they always move correctly?
