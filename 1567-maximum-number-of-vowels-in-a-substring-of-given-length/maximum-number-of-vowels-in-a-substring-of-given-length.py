class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        l,r=0,k-1
        vowels=0
        for i in range(k):
            if s[i] in {'a', 'e', 'i', 'o','u'}:
                vowels+=1
        max_vowels=vowels
        while r<len(s)-1:
            if s[l] in {'a', 'e', 'i', 'o','u'}:
                vowels-=1
            l+=1
            r+=1
            if s[r] in {'a', 'e', 'i', 'o','u'}:
                vowels+=1
            max_vowels=max(max_vowels,vowels)
        return max_vowels


        