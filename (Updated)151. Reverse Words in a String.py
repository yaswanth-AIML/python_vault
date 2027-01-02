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
        return " ".join(li[::-1])
