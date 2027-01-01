class UnionFind:
    def __init__(self, n: int):
        self.size = [1] * n
        self.parent = [i for i in range(n)]

    def FindParent(self, node: int) -> int :
        if self.parent[node] == node:
            return node
        self.parent[node] = self.FindParent(self.parent[node])
        return self.parent[node]

    def UnionbySize(self, u: int, v: int):
        ul_u = self.FindParent(u)
        ul_v = self.FindParent(v)
        if ul_u == ul_v : return False
        if self.size[ul_u] > self.size[ul_v]:
            self.parent[ul_u] = ul_v
            self.size[ul_v] += self.size[ul_u]
        else:
            self.parent[ul_v] = ul_u
            self.size[ul_u] += self.size[ul_v]
        return True

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf = UnionFind(n)
        count = n

        for u, v in edges:
            if uf.UnionbySize(u, v):
                count -= 1
        return count

        