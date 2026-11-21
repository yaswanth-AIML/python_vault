class Solution:
    def secondHighest(self, s: str) -> int:
        k=set(['1','2','3','4','5','6','7','8','9','10','0'])
        l=[]
        for i in s:
            if i in k:
                l.append(int(i))
        if len(l)==0:
            return -1
        if len(l)==1:
            return -1
        maxi=max(l)
        second=-1
        for i in l:
            if i>second and i<maxi:
                second=i
        if second==maxi:
            return -1
        else:
            return second
