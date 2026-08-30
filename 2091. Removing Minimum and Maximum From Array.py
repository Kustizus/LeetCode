class Solution(object):
    def minimumDeletions(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        x, y = nums.index(min(nums)), nums.index(max(nums))
        if x > y:
            x, y = y, x
        return min(min(y + 1, len(nums) - x), len(nums) - y + x + 1)