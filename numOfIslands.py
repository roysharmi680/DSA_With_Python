class Solution:
    def numOfIslands(self, n, m, A):
        parent = list(range(n * m))
        rank = [0] * (n * m)
        visited = set()

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px == py:
                return False

            if rank[px] < rank[py]:
                parent[px] = py
            elif rank[px] > rank[py]:
                parent[py] = px
            else:
                parent[py] = px
                rank[px] += 1

            return True

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        count = 0
        ans = []

        for r, c in A:
            if (r, c) in visited:
                ans.append(count)
                continue

            visited.add((r, c))
            count += 1

            current = r * m + c

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < n and 0 <= nc < m and (nr, nc) in visited:
                    neighbour = nr * m + nc

                    if union(current, neighbour):
                        count -= 1

            ans.append(count)

        return ans