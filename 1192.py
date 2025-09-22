class Solution:
    def criticalConnections(self, n: int, connections: List[List[int]]) -> List[List[int]]:
        graph = [[] for _ in range(n)]
        for node, neighbor in connections:
            graph[node].append(neighbor)
            graph[neighbor].append(node)

        discovery_time = [-1] * n
        low_discovery_time = [-1] * n
        res = []
        time = [0]

        def dfs(node, parent):
            discovery_time[node] = low_discovery_time[node] = time[0]
            time[0] += 1
            for neighbor in graph[node]:
                if neighbor == parent:
                    continue
                if discovery_time[neighbor] == -1:
                    dfs(neighbor, node)
                    low_discovery_time[node] = min(low_discovery_time[node], low_discovery_time[neighbor])
                    if low_discovery_time[neighbor] > discovery_time[node]:
                        res.append([node, neighbor])
                else:
                    low_discovery_time[node] = min(low_discovery_time[node], discovery_time[neighbor])

        for i in range(n):
            if discovery_time[i] == -1:
                dfs(i, -1)
        return res