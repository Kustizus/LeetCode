class Solution:
    def rearrangeString(self, s: str, x: str, y: str) -> str:
        ans = ""
        for k in s:
            if k == y:
                ans += k
        for k in s:
            if k == x:
                ans += k
        for k in s:
            if k != x and k != y:
                ans += k
        return ans