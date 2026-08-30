class Solution:
    def minimumSum(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        
        def f(a, b, c, d, val):
            if val == 1:
                ok = False
                x, y, z, t = c, d, a, b
                for i in range(a, c + 1):
                    for j in range(b, d + 1):
                        if grid[i][j]:
                            ok = True
                            x, y, z, t = min(x, i), min(y, j), max(z, i), max(t, j)
                if not ok:
                    return 0
                return (z - x + 1) * (t - y + 1)

            if val == 2:               
                ans = (c - a + 1) * (d - b + 1)
                for i in range(a, c):
                    ans = min(ans, f(a, b, i, d, 1) + f(i + 1, b, c, d, 1))
                for i in range(b, d):
                    ans = min(ans, f(a, b, c, i, 1) + f(a, i + 1, c, d, 1))
                return ans

            if val == 3:
                ans = (c - a + 1) * (d - b + 1)
                for i in range(a, c):
                    ans = min(ans, f(a, b, i, d, 1) + f(i + 1, b, c, d, 2))
                    ans = min(ans, f(a, b, i, d, 2) + f(i + 1, b, c, d, 1))
                for i in range(b, d):
                    ans = min(ans, f(a, b, c, i, 1) + f(a, i + 1, c, d, 2))
                    ans = min(ans, f(a, b, c, i, 2) + f(a, i + 1, c, d, 1))
                return ans

        return f(0, 0, n - 1, m - 1, 3)