class Solution(object):
    def numberOfSubarrays(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        def at_most(max_odd):
            if max_odd < 0:
                return 0
            left = 0
            odd_count = 0
            total = 0

            for right, num in enumerate(nums):
                if num % 2 == 1:
                    odd_count += 1

                while odd_count > max_odd:
                    if nums[left] % 2 == 1:
                        odd_count -= 1
                    left += 1

                # All subarrays ending at `right` with start in [left, right] are valid
                total += right - left + 1

            return total

        return at_most(k) - at_most(k - 1)