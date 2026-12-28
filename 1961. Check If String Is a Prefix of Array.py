class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        left=0
        right=len(words[0])-1
        k=0
        while left<len(s)and k<len(words):
            h=words[k]
            length=len(h)
            if h==s[left:right+1]and right-left+1==length:
                left=right+1
                k+=1
            else:
                return False
            if k<len(words):
                right=left+len(words[k])-1
        if left==len(s):
            return True
        else:
            return False
