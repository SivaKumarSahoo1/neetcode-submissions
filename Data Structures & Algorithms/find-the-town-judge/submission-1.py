class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        degree = [0] * (n + 1)          # O(N) time & space

        for u, v in trust:              # O(E) time — runs once per edge
            degree[u] -= 1
            degree[v] += 1

        for person in range(1, n + 1):  # O(N) time — runs once per node
            if degree[person] == n - 1:
                return person

        return -1