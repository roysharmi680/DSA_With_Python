class Solution:
    def accountsMerge(self, accounts):
        n = len(accounts)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px == py:
                return

            if rank[px] < rank[py]:
                parent[px] = py
            elif rank[px] > rank[py]:
                parent[py] = px
            else:
                parent[py] = px
                rank[px] += 1

        email_map = {}

        for i in range(n):
            for email in accounts[i][1:]:
                if email in email_map:
                    union(i, email_map[email])
                else:
                    email_map[email] = i

        merged = {}

        for email, index in email_map.items():
            root = find(index)

            if root not in merged:
                merged[root] = []

            merged[root].append(email)

        ans = []

        for index, emails in merged.items():
            name = accounts[index][0]
            ans.append([name] + sorted(emails))

        return ans