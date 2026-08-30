class Solution(object):
    def fourSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[List[int]]
        """

        ans = []

        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                for k in range(j + 1, len(nums)):
                    if target - (nums[i] + nums[j] + nums[k]) in nums[k + 1:]:
                        ar = [nums[i], nums[j], nums[k], target - (nums[i] + nums[j] + nums[k])]
                        ar.sort()
                        ans.append(ar)

        ans = list(set(tuple(i) for i in ans))
        return ans