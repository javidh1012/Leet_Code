class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        # res = []
        # nums = set()
        # for i in range(len(nums1)):
        #     if nums1[i] in nums2:
        #         continue
        #     else:
        #         nums.add(nums1[i])
        # res.append(list(nums))
        # nums = set()
        # for i in range(len(nums2)):
        #     if nums2[i] in nums1:
        #         continue
        #     else:
        #         nums.add(nums2[i])
        # res.append(list(nums))
        # return res
        set1= set(nums1)
        set2= set(nums2)
        ans1 = list(set1-set2)
        ans2 = list(set2-set1)
        return [ans1,ans2]

        