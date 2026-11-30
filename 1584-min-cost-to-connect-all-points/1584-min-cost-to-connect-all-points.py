class Solution(object):
    def minCostConnectPoints(self, points):
        """
        :type points: List[List[int]]
        :rtype: int
        """
        
        adj = {i:[] for i in range(len(points))}

        for i in range(len(points)):
            x1, y1 = points[i]
            for j in range(i + 1, len(points)):
                x2, y2 = points[j]
                cost = abs(x1- x2) + abs(y1 - y2)
                adj[i].append([cost, j]) 
                adj[j].append([cost, i]) #bidirectional

        #Prims alg
        minCost = 0
        visit = set()
        minHeap = [[0,0]]
        while len(visit) < len(points):
            cost, i = heapq.heappop(minHeap)
            if i in visit:
                continue
            minCost += cost
            visit.add(i)
            for neiCost, nei in adj[i]:
                if nei not in visit:
                    heapq.heappush(minHeap, [neiCost, nei])
        return minCost
