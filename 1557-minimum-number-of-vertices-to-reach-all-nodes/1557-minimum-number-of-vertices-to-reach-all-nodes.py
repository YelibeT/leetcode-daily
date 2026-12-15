class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        incoming = [0] * (n)
        outgoing = [0] * (n)
        for node,ver in edges:
            outgoing[node] += 1
            incoming[ver] +=1
        ans = []
        for i in range(n):
            if incoming[i] == 0:
                ans.append(i)
        return ans