import math

class Solution:
    def numSquarefulPerms(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[0] * n for _ in range(1 << n)]

        def f(val):
            x = int(math.sqrt(val))
            if x * x == val:
                return True
            return False

        for bitmask in range(1, 1 << n):
            d = []
            for b in range(n):
                if (bitmask >> b) & 1:
                    d.append(b)
            for i in range(len(d)):
                for j in range(len(d)):
                    if i != j and f(nums[d[i]] + nums[d[j]]):
                        dp[bitmask][d[i]] += dp[bitmask ^ (1 << d[i])][d[j]]
            if len(d) == 1:
                dp[bitmask][d[0]] = 1

        d, count = 1, 1
        nums.sort()
        for i in range(1, n):
            if nums[i] == nums[i - 1]:
                count += 1
            else:
                d *= math.factorial(count)
                count = 1
        d *= math.factorial(count)

        return sum(dp[(1 << n) - 1]) // d