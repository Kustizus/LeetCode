class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        n, m = n - 1, m - 1
        ans = 1
        for i in range(m + 1, n + m + 1):
            ans *= i
        for i in range(1, n + 1):
            ans //= i
        return ans