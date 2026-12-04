class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        res = []
        highest_num_candies = max(candies)
        for candy in candies:
            res.append((candy+extraCandies) >= highest_num_candies)
        return res

        