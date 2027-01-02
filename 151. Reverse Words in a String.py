class Solution:
    def reverseWords(self, s: str) -> str:
        li=[]
        i=0
        while i<(len(s)):
            if s[i]!=" ":
                k=""
                while i<len(s) and s[i]!=" ":
                    k+=s[i]
                    i+=1
                li.append(k)
            i+=1
        k=""
        for i in range(len(li)-1,-1,-1):
            k+=li[i]
            k+=" "
        return k[:-1]
