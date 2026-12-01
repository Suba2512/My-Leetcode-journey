class Solution(object):
    def canJump(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        n=len(nums)
        m=0
        for i in range(n):
            if i>m:
                return False
            m=max(m,i+nums[i])
            if m>=n-1:
                return True
