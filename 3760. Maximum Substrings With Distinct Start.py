class Solution(object):
    def maxDistinct(self, s):
        """
        :type s: str
        :rtype: int
        """
        
        ans = 0
        mp = {}
        for k in s:
            if not mp.get(k, False):
                ans += 1
            mp[k] = True
        return ans
