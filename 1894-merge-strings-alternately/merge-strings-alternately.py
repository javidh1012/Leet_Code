class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        pt1,pt2=0,0
        res=''
        for i in range(min(len(word1),len(word2))):
            res+=word1[pt1]
            res+=word2[pt2]
            pt1+=1
            pt2+=1
        if len(word1) > len(word2):
            res += word1[pt1:]
        else:
            res += word2[pt2:]

        return res

        