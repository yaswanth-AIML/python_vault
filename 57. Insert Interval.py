class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        li=[]
        intervals.append(newInterval)
        intervals.sort()
        li.append(intervals[0])
        for i in range(1,len(intervals)):
            if intervals[i][0]<=li[-1][-1]:
                li[-1][-1]=max(li[-1][-1],intervals[i][-1])
            else:
                li.append(intervals[i])
        return li
