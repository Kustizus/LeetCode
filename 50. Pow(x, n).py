class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        
        def pow(x, n):
            if not n:
                return 1
            if n == 1:
                return x
            d = pow(x, n // 2)
            return d * d if not n % 2 else d * d * x

        return pow(x, n) if n >= 0 else 1 / pow(x, -n)