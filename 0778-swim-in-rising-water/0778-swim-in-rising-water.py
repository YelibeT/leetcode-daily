class Solution(object):
    def swimInWater(self, grid):
        """

        o(n2logn)
        gready-> bfs with priority queue
        minimize the maximum height along the path
        try the minm height first
        """
        N = len(grid)
        visit = set()
        minH = [[grid[0][0], 0,0]]
        dirs = [[0,1], [0, -1], [1,0], [-1, 0]]

        visit.add((0,0))
        while minH:
            t,r,c = heapq.heappop(minH)
            if r == N -1 and c == N - 1:
                return t
            for dr, dc in dirs:
                newRow, newCol = r + dr, c + dc
                if newRow < 0 or newRow >= N or newCol < 0 or newCol >= N or (newRow, newCol) in visit:
                    continue
                
                visit.add((newRow, newCol))
                heapq.heappush(minH, [max(t, grid[newRow][newCol]), newRow, newCol])