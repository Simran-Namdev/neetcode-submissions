class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = {i:[] for i in range(numCourses)}
        for i , j in prerequisites:
            adj[i].append(j)

        visit = set()
        safe = set()
        res = []

        def dfs(node):
            if node in visit:
                return False
            if node in safe:
                return True
            visit.add(node)
            for nei in adj[node]:
                if nei in visit:
                    return False
                dfs(nei)
            visit.remove(node)
            safe.add(node)
            res.append(node)

            return True
        
        
        for i in range(numCourses):
            if not dfs(i):
                return []

        return res
        