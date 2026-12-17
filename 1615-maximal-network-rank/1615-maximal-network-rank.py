class Solution(object):
    def maximalNetworkRank(self, n, roads):
        adj = {i: set() for i in range(n)}

        for u, v in roads:
            adj[u].add(v)
            adj[v].add(u)

        result = float('-inf')

        for i in range(n):
            u = len(adj[i])

            for j in range(n):
                if i == j:
                    continue

                v = len(adj[j])

                if j in adj[i]:
                    v -= 1

                result = max(result, u + v)

        return result

        