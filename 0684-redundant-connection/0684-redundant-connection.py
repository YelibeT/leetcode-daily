class Solution(object):
    def findRedundantConnection(self, edges):
        """
        #union find
        """

        parent = [i for i in range(len(edges) + 1)]
        print(parent)
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        for u, v in edges:
            rootU = find(u)
            rootV = find(v)
            

            if rootU == rootV:
                return [u, v]

            parent[rootV] = rootU #make connections
        