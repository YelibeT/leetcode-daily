class Solution(object):
    def findCircleNum(self, isConnected):
        """
        if i==j: its connected to itself
        if isConnected[i][j] == 1 and i != j then city i and city j are connected 
        """
        count = 0
        visited = set()
        
        def dfs(i):
            visited.add(i)
            for j in range(len(isConnected)):
                if isConnected[i][j] and j not in visited:
                    dfs(j)
            return 
        
        for i in range(len(isConnected)):
            if i not in visited:
                count += 1
                dfs(i)
        return count
        