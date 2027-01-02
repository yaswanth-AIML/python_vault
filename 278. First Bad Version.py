# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:
class Solution:
    def firstBadVersion(self, n: int) -> int:
        mini=n
        low=1
        high=n
        while low<high:
            mid=(low+high)//2
            k=isBadVersion(mid)
            if k==True:
                mini=min(mini,mid)
            if k==True:
                high=mid
            else:
                low=mid+1
        return mini
