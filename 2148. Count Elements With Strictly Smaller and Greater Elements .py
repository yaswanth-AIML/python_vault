class Solution:
    def countElements(self, nums: list[int]) -> int:
        maxi=max(nums)
        mini=min(nums)
        ans=0
        for i in nums:
            if i<maxi and i>mini:
                ans+=1
        return ans
