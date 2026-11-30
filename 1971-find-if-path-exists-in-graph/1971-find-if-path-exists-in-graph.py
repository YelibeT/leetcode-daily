class Solution(object):
    def validPath(self, n, edges, source, destination):
        """
        :type n: int
        :type edges: List[List[int]]
        :type source: int
        :type destination: int
        :rtype: bool
        """

        visited = set()
        graph = defaultdict(list)

        for i, j in edges:
            graph[i].append(j)
            graph[j].append(i)

        def dfs(i):
            visited.add(i)
            if i == destination:
                return True
            for nei in graph[i]:
                if nei not in visited:
                    if dfs(nei):
                        return True
            return False

        return dfs(source)