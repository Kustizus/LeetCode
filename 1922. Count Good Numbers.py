class Solution:
    def countGoodNumbers(self, n: int) -> int:
        mod = 10 ** 9 + 7

        def power(x, y):
            ans = 1
            while y:
                if y % 2:
                    ans = (ans * x) % mod
                x = (x * x) % mod
                y //= 2
            return ans

        count = (power(5, (n + 1) // 2) * power(4, n // 2)) % mod
        return count