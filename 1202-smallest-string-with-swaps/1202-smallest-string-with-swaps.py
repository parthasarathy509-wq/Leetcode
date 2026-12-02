class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        res = [None]*n
        ans = 0
        edges = [[] for i in range(n)]
        for i, j in pairs:
            edges[i].append(j)
            edges[j].append(i)
        seen = [False]*n
        comp = []
        def dfs(x):
            seen[x] = True
            comp.append(x)
            for i in edges[x]:
                if not seen[i]:
                    dfs(i)
        for i in range(n):
            if not seen[i]:
                comp = []
                dfs(i)
                l = sorted([s[i] for i in comp])
                for pos, e in zip(sorted(comp), l):
                    res[pos] = e
        return ''.join(res)
                