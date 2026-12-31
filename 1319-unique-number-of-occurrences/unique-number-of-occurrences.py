class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        hash_map = {}
        for num in arr:
            if num in hash_map:
                hash_map[num] += 1
            else:
                hash_map[num] = 1
        count = set()
        for key in hash_map: 
            if hash_map[key] in count:
                return False
            count.add(hash_map[key])
        return True
        



        