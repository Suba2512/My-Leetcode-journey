class Solution(object):
    def eraseOverlapIntervals(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """
        intervals.sort(key=lambda x:x[1])
        c=0
        l=float('-inf')
        for s,e in intervals:
            if s>=l:
                c+=1
                l=e
        return len(intervals)-c

        