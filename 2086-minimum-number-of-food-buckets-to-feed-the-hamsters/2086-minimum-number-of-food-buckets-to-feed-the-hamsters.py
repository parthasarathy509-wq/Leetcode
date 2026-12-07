class Solution:
    def minimumBuckets(self, street: str) -> int:
        n = len(street)
        l = [i for i in range(n) if street[i] == 'H']
        if len(l) == 0:
            return 0
        res = 0
        done = [False]*n
        for i in l:
            if done[i]:
                continue
            if i+1 < n and street[i+1] == '.':
                res += 1
                if i+2 < n:
                    done[i+2] = True
            elif i and street[i-1] == '.':
                res += 1
            else:
                return -1
        return res