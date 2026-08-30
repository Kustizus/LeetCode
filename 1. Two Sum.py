class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        index = {}

        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in index:
                return [index[complement], i]
            index[nums[i]] = i
