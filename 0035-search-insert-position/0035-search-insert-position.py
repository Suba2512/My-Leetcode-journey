class Solution(object):
    def searchInsert(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        n=len(nums)
        l=0
        r=n-1
        ans=n
        while l<=r:
            m=(l+r)//2
            if nums[m]>=target:
                ans=m
                r=m-1
            else:
                l=m+1
        return ans
        