class Solution(object):
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        
        ans = []
        
        def back(s, x, y, val):
            if not max(x, y):
                ans.append(s)
            if x:
                back(s + "(", x - 1, y, val + 1)
            if y and val:
                back(s + ")", x, y - 1, val - 1)
                
        back("", n, n, 0)
        return ans