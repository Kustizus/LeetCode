class Solution:
    def reverse(self, x: int) -> int:
        s = str(x)
        ok = False
        if s[0] == '-':
            s = s[1:]
            ok = True
        s = s[::-1]
        while s[0] == '0' and len(s) > 1:
            s = s[1:]
        if ok:
            s = "-" + s
        ans = int(s)
        if abs(ans) > 2 ** 31 - 1:
            return 0
        return ans