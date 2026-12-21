from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        n, m = len(grid), len(grid[0])
        q = deque()

        # Add all treasures
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 0:
                    q.append((i, j))

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while q:
            i, j = q.popleft()

            for di, dj in directions:
                r, c = i + di, j + dj

                if (0 <= r < n and 0 <= c < m
                    and grid[r][c] == 2147483647):

                    grid[r][c] = grid[i][j] + 1
                    q.append((r, c))