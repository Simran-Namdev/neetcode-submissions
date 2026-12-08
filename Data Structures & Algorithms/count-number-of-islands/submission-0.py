class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visit = set()
        res = 0
        n, m = len(grid), len(grid[0])

        def dfs(i, j):
            if (i >= n or i < 0 or j < 0 or j >= m or (i, j) in visit or grid[i][j] == "0") :
                return 
            visit.add((i, j))
            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)
        
        for i in range(n):
            for j in range(m):
                if (i, j) not in visit and grid[i][j] == "1":
                    res += 1
                    dfs(i, j)
        
        return res
        