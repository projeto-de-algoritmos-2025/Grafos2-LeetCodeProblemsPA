import heapq

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)

        def manhattan(i, j):
            return abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
            
        visited = set()
        min_heap = [(0, 0)]  
        total = 0
        edges_used = 0

        while len(visited) < n:
            cost, node = heapq.heappop(min_heap)
            if node in visited:
                continue
            visited.add(node)
            total += cost

            for neighbor in range(n):
                if neighbor not in visited:
                    heapq.heappush(min_heap, (manhattan(node, neighbor), neighbor))

        return total