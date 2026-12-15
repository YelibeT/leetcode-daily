class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        """
        t->nobody
        everybody->t
        town judge doesnt trust itself
        [1,2] if 1 trust 2 one has to be a commoner and 2 the town judge
        so anyone in ai is a commoner not the town judge and the town judge may or maynot be in bi
        [[1,3],[2,3],[3,1]] 3 shouldnt have trusted 1 so -1 it created a cycle
        if n then len(trust)==n-1
        """
        balance = [0] * (n + 1)
        for a, b in trust:
            balance[a] -= 1  # a trusts someone
            balance[b] += 1  # b is trusted
        print(balance)
        for i in range(1, n + 1):
            if balance[i] == n - 1:
                return i
        return -1
