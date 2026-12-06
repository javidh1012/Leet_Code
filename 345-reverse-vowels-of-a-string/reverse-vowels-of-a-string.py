class Solution:
    def reverseVowels(self, s: str) -> str:
        vowles = []
        for char in s:
            if char.lower() in ['a','e','i','o','u']:
                vowles.append(char)
        LenVowles = len(vowles)-1
        res = []
        for i in range(len(s)):
            if s[i].lower() in ['a','e','i','o','u']:
                res.append(vowles[LenVowles])
                LenVowles-=1
            else:
                res.append(s[i])
        return ''.join(res)

                
        