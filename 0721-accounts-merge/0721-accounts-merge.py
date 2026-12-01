class Solution:
    def find(self, x):
        if self.parents[x] != x:
            self.parents[x] = self.find(self.parents[x])
        return self.parents[x]

    def union(self, a, b):
        self.parents[self.find(a)] = self.find(b)

    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        self.parents = list(range(len(accounts)))

        ownership = {}

        for i, (j, *emails) in enumerate(accounts):
            for email in emails:
                if email in ownership:
                    self.union(i, ownership[email])
                ownership[email] = i

        ans = collections.defaultdict(list)

        for email, owner in ownership.items():
            ans[self.find(owner)].append(email)

        return [
            [accounts[i][0]] + sorted(emails)
            for i, emails in ans.items()
        ]
        