class Solution:
    def splitArray(self, nums, k):
        low = max(nums)
        high = sum(nums)
        while low <= high:
            mid = (low + high) // 2
            count = 1
            curr_sum = 0
            for x in nums:
                if curr_sum + x <= mid:
                    curr_sum += x
                else:
                    count += 1
                    curr_sum = x
            if count <= k:
                high = mid - 1
            else:
                low = mid + 1
        return low
