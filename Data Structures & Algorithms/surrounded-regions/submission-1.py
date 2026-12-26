class Solution:
    def solve(self, board: List[List[str]]) -> None:
        n, m = len(board), len(board[0])

        q = deque()
        visit = set()

        for r in range(n):
            if board[r][0] == 'O':
                q.append((r, 0))
                visit.add((r, 0))
            if board[r][m - 1] == 'O':
                q.append((r, m - 1))
                visit.add((r, m - 1))

        for c in range(m):
            if board[0][c] == 'O':
                q.append((0, c))
                visit.add((0, c))
            if board[n - 1][c] == 'O':
                q.append((n - 1, c))
                visit.add((n - 1, c))
        
        direc = [ (1, 0), (0, 1), (-1, 0), (0, -1)]

        while q:
            r, c = q.popleft()
            for dr, dc in direc:
                R, C = r + dr, c + dc
                if 0 <= R < n and 0 <= C < m and board[R][C] == 'O' and (R, C) not in visit:
                    q.append((R, C))
                    visit.add((R, C))

        for r in range(n):
            for c in range(m):
                if (r, c) not in visit and board[r][c] == 'O':
                    board[r][c] = 'X'

        
            

        