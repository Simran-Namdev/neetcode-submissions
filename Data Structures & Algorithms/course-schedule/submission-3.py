class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i:[] for i in range(numCourses)}

        for i, j in prerequisites:
            adj[i].append(j)
        
        visit = set()
        def dfs(node):
            if node in visit:
                return False
            
            if adj[node] == []:
                return True

            visit.add(node)

            for nei in adj[node]:
                if not dfs(nei):
                    return False
            adj[node] = []
            visit.remove(node)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False
       
        return True


        