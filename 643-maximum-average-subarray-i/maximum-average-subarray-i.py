class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        l,r=0,0
        total=0
        max_sub_avg=float('-inf')
        while r < k:
            total+=nums[r]
            r+=1
        max_sub_avg = total/k 

        while r<len(nums):
            total-=nums[l]
            total+=nums[r]
            max_sub_avg=max(max_sub_avg,total/k)
            l+=1
            r+=1
        return max_sub_avg

        # l, r = 0, 0

        # total = 0
        # max_avg = float('-inf')

        # # Calculate the first window sum
        # while r < k:
        #     total += nums[r]
        #     r += 1

        # max_avg = total / k

        # # Slide the window
        # while r < len(nums):

        #     total -= nums[l]  # Remove outgoing element
        #     total += nums[r]  # Add incoming element

        #     max_avg = max(max_avg, total / k)

        #     l += 1
        #     r += 1

        # return max_avg

        