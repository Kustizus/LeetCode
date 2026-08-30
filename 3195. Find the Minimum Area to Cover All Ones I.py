class Solution:
    def minimumArea(self, grid: List[List[int]]) -> int:
        a, b, c, d = len(grid), len(grid[0]), 0, 0
        for i in range(0, len(grid)):
            for j in range(0, len(grid[0])):
                if grid[i][j]:
                    a, b, c, d = min(a, i), min(b, j), max(c, i), max(d, j)
        return (c - a + 1) * (d - b + 1)