class Solution(object):
    def findMinimumOperations(self, s1, s2, s3):
        """
        :type s1: str
        :type s2: str
        :type s3: str
        :rtype: int
        """
        
        d = [s1, s2, s3]
        d.sort()
        ans = min(len(d[0]), len(d[2]))
        for i in range(min(len(d[0]), len(d[2]))):
            if d[0][i] != d[2][i]:
                ans = i
                break
        
        return len(s1) + len(s2) + len(s3) - ans * 3 if ans else -1