class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        li={}
        for i in edges:
            for j in i:
                if j in li:
                    li[j]+=1
                else:
                    li[j]=1
        maxi=0
        ans=0
        for key,value in li.items():
            if value>maxi:
                maxi=value
                ans=key
        return ans
