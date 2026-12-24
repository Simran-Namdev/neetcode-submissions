class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        q = deque()
        time = 0
        fresh = 0

        for r in range(n):
            for c in range(m):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        direction = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while q and fresh > 0:
            length = len(q)
            for _ in range(length):
                r, c = q.popleft()
                for i, j in direction:
                    nr, nc = r + i, c + j
                    if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        q.append((nr, nc))
            time += 1

        return time if fresh == 0 else -1 
        