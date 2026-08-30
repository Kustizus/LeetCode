class Solution(object):
    def maxPairStrength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        def gcd(a, b):
            if a < b:
                a, b = b, a
            while b:
                a, b = b, a % b
            return a

        n, ans = len(nums), 0
        for i in range(n):
            for j in range(i + 1, n):
                s = nums[i] * nums[j]
                if s <= ans:
                    continue
                d = gcd(nums[i], nums[j])
                ans = max(ans, s // (d * d))
        return ans