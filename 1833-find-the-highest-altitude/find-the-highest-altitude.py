class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        max_alt=0
        prev_gain=0
        for num in gain:
            prev_gain+=num
            max_alt=max(max_alt,prev_gain)
        return max_alt