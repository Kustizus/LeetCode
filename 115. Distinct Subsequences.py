class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        dp = [0] * len(t) 
        for k in s:
            for i in range(len(t) - 1, -1, -1):
                if t[i] == k:
                    if not i:
                        dp[i] += 1
                    else:
                        dp[i] += dp[i - 1]
        return dp[-1]