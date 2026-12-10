from collections import defaultdict

class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        parent = {}
        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra
        
        email_to_name = {}
        for acc in accounts:
            name, first = acc[0], acc[1]
            for email in acc[1:]:
                if email not in parent:
                    parent[email] = email
                email_to_name[email] = name
                union(first, email)
        groups = defaultdict(list)
        for email in parent:
            groups[find(email)].append(email)
        return [[email_to_name[root]] + sorted(emails) for root, emails in groups.items()]  