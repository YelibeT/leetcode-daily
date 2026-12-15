class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        """
        center is the node connected to every other node
        adjcency matrix: 1:[2,3,4]
                         2:[1]
                         3:[1]
                         4:[1]
                         5:[1]
        1:[2]
        2:[1,3,4]
        3:[2] so if one node has more than one neighbor it can be the center
        """
        adj = defaultdict(list)
        for node, neighbor in edges:
            adj[node].append(neighbor)
            adj[neighbor].append(node)
        print(adj)
        for keys, vals in adj.items():
            if len(vals) > 1:
                return keys
            