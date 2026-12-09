class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        s = [*map(ord, s)]
        sub = [*map(ord, sub)]
        good = [[i == j for i in range(128)] for j in range(128)]
        for i, j in mappings:
            good[ord(i)][ord(j)] = 1
        return any(all(good[i][j] for i, j in zip(sub, islice(s, x, None))) for x in range(len(s)-len(sub)+1))