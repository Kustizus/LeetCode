class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """

        post_l, post_r = 0, 0
        dp = [[False] * len(s) for _ in range(len(s))]
        for l in range(1, len(s) + 1):
            for i in range(len(s) - l + 1):
                j = i + l - 1
                if i == j:
                    dp[i][j] = True
                else:
                    dp[i][j] = (s[i] == s[j]) and (l == 2 or dp[i + 1][j - 1])
                if dp[i][j]:
                    if l > post_r - post_l + 1:
                        post_l, post_r = i, j
        ans = s[post_l:post_r + 1]
        return ans