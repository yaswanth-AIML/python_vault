class Solution:
    def isLongPressedName(self, name: str, typed: str) -> bool:
        k1=0
        k2=0
        while k2<len(typed):
            if k1<len(name) and typed[k2]==name[k1]:
                k1+=1
                k2+=1
            elif k2>0 and typed[k2-1]==typed[k2]:
                k2+=1
            else:
                return False
        if len(name)==k1:
            return True
        else:
            return False
