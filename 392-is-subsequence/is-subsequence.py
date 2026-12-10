class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        pt1=0
        if s == '':
            return True
        for pt2 in range(len(t)):
            if s[pt1] == t[pt2]:
                pt1+=1
                if pt1 == len(s):
                    return True
        return False

        
#What happens to your loop if s is empty from the start
#Check if one string is a subsequence of another using two pointers.
