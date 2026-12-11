class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        # nums.sort()
        # l,r=0,len(nums)-1
        # count=0
        # while l < r:
        #     if nums[l]+nums[r] == k:
        #         count+=1
        #         l+=1
        #         r-=1
        #     elif nums[l] + nums[r] < k:
        #         l+=1
        #     else:
        #         r-=1
        # return count
        hash_map = {}
        pairs=0
        for num in nums:
            x = k - num
            if hash_map.get(x,0) > 0:
                pairs += 1 
                hash_map[x]-=1
            else:
                hash_map[num] = hash_map.get(num,0)+1
        return pairs



