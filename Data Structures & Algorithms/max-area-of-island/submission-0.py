class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        visit = set()
        res = 0

        def dfs(i, j):
            if (i >= n or i < 0 or j >= m or j < 0  or grid[i][j] == 0 or (i, j) in visit):
                return 0
            
            visit.add((i, j))
            return 1 + dfs(i + 1, j) + dfs(i - 1, j) + dfs(i, j + 1) + dfs(i, j - 1)

        for i in range(n):
            for j in range(m):
                if (i, j) not in visit and grid[i][j] == 1:
                    res = max(res, dfs(i, j))
        return res