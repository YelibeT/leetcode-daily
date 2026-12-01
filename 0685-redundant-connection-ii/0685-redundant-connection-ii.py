class Solution(object):
    def findRedundantDirectedConnection(self, edges):
        """
        #there is a cycle-> remove the cycle
        #there is 2indegrees-> a treenode only allows 1 so remove
        #there is a cycle and 2indegrees->
        """

        parent = [i for i in range(len(edges) + 1)]
        incommingEdge = collections.defaultdict(list)
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        ans = []
        def union(u, v):
            rootU = find(u)
            rootV = find(v)

            if rootU == rootV:
                return False

            parent[rootV] = rootU #make connections
        
        def unionFind(edges):
            for u, v in edges:
                if union(u, v) == False:
                    return [u, v]

            return -1
        # Get the incoming edges and check if there is any node with 2 incoming edges
        # if so remove the last edge and check if it resolves the cycle if not the other edge is the answer
        for u, v in edges:
            incommingEdge[v].append(u)
        for node in incommingEdge:
            if len(incommingEdge[node]) > 1:
                edge1 = [incommingEdge[node][0], node]
                edge2 = [incommingEdge[node][1], node]

                edges.remove(edge2)

                if unionFind(edges) == -1:
                    return edge2
                return edge1
        return unionFind(edges)
        