class MinHeap:
    def __init__(self):
        self.data = []

    def push(self, item):
        self.data.append(item)
        self._sift_up(len(self.data) - 1)

    def pop(self):
        if not self.data:
            return None
        if len(self.data) == 1:
            return self.data.pop()

        root = self.data[0]
        self.data[0] = self.data.pop()
        self._sift_down(0)
        return root

    def _sift_up(self, idx):
        parent = (idx - 1) // 2
        while idx > 0 and self.data[idx][0] < self.data[parent][0]:
            self.data[idx], self.data[parent] = self.data[parent], self.data[idx]
            idx = parent
            parent = (idx - 1) // 2

    def _sift_down(self, idx):
        size = len(self.data)
        while True:
            left = 2 * idx + 1
            right = 2 * idx + 2
            smallest = idx

            if left < size and self.data[left][0] < self.data[smallest][0]:
                smallest = left
            if right < size and self.data[right][0] < self.data[smallest][0]:
                smallest = right

            if smallest == idx:
                break

            self.data[idx], self.data[smallest] = self.data[smallest], self.data[idx]
            idx = smallest

    def __len__(self):
        return len(self.data)


class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0

        m, n = len(matrix), len(matrix[0])
        dp = [[1] * n for _ in range(m)]
        directions = [(0,1), (0,-1), (1,0), (-1,0)]

        # cria heap com todas as células
        heap = MinHeap()
        for i in range(m):
            for j in range(n):
                heap.push((matrix[i][j], i, j))

        max_len = 1
        while len(heap) > 0:
            val, i, j = heap.pop()

            for di, dj in directions:
                ni = i + di
                nj = j + dj
                
                if 0 <= ni < m and 0 <= nj < n and matrix[ni][nj] > val:
                    dp[ni][nj] = max(dp[ni][nj], dp[i][j] + 1)
                    max_len = max(max_len, dp[ni][nj])

        return max_len
