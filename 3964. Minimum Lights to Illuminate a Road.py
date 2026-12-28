class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        diff=[0]*(n + 1)
        for i in range(n):
            if lights[i]>= 1:
                front=max(0,i-lights[i])
                back=min(n-1,i+lights[i])
                diff[front]+=1
                diff[back+1]-=1
        updated=[0]*n
        current=0
        for i in range(n):
            current+=diff[i]
            if current>0:
                updated[i]=1
        h=0
        li=[]
        for i in updated:
            if i==1 and h==0:
                h=1
                li.append(i)
            elif i==1 and h==1:
                pass
            else:
                h=0
                li.append(i)
        ans=0
        count=0
        for i in li:
            if i==0 and count<3:
                count+=1
            elif i==0 and count==3:
                ans+=1
                count=1
            elif i==1 and count>0:
                ans+=1
                count=0
        if count>0:
            ans+=1
        return ans
