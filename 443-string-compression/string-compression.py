class Solution:
    def compress(self, chars: list[str]) -> int:
        l,r,=0,1
        groups = []
        while r<len(chars):
            if chars[l] == chars[r]:
                r+=1
            else:
                groups.append(chars[l:r])
                l=r
                r+=1
        groups.append(chars[l:r])
        char =''
        for subset in  groups:
            char += subset[0]
            if len(subset) > 1:
                char += str(len(subset))
        for i in range(len(char)):
            chars[i] = char[i]
        return len(char)

        

            

          
