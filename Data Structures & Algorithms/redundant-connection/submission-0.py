class UnionFind:
    def __init__(self, n: int):
        self.size = [1] * (n + 1)
        self.parent = [i for i in range(n + 1)]
    
    def FindParent(self, node: int) -> int:
        if node == self.parent[node]:
            return node
        self.parent[node] = self.FindParent(self.parent[node])
        return self.FindParent(self.parent[node])
    
    def UnionbySize(self, u: int, v: int) -> bool:
        ul_u, ul_v = self.FindParent(u), self.FindParent(v)
        if ul_u == ul_v: return False
        elif self.size[ul_u] > self.size[ul_v]:
            self.size[ul_v] += self.size[ul_u]
            self.parent[ul_u] = ul_v
        else:
            self.size[ul_u] += self.size[ul_v]
            self.parent[ul_v] = ul_u
        return True

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        uf = UnionFind(len(edges))

        for u, v in edges:
            if not uf.UnionbySize(u, v):
                return [u, v]

        