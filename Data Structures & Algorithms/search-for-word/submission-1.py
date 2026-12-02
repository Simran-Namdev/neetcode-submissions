class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        n, m = len(board), len(board[0])
        
        def backtrack(i, j, c, visit):
            if c == len(word):
                return True
            
            if (i, j) in visit or i >= n or j >= m or i < 0 or j < 0:
                return False
            
            if board[i][j] == word[c]: 
                c += 1
                visit.add((i, j))
                f = (backtrack(i + 1, j, c, visit) or
                backtrack(i , j + 1, c, visit) or
                backtrack(i - 1, j, c, visit) or
                backtrack(i , j - 1, c, visit))
                visit.remove((i,j))
                return f
            return False
        
        for i in range(len(board)):
            for j in range(m):
                if backtrack(i, j, 0, set()):
                    return True
        return False

            


        