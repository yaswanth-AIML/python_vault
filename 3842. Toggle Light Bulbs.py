class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        di={}
        for i in bulbs:
            if i in di:
                di[i]+=1
            else:
                di[i]=1
        li=[]
        for key,value in di.items():
            if value%2==1:
                li.append(key)
        return sorted(li)
