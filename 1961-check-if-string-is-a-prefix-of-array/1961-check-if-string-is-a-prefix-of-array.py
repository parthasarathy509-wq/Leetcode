class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        t = ''
        for i in words:
            t += i
            if s == t:
                return True
        return False