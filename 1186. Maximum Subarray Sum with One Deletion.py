class Solution(object):
    def maximumSum(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """

        n = len(arr)
        if n == 1:
            return arr[0]

        pre, suf = [0] * n, [0] * n
        pre[0] = arr[0]
        for i in range(1, n):
            pre[i] = pre[i - 1] + arr[i]
        suf[n - 1] = arr[n - 1]
        for i in range(n - 2, -1, -1):
            suf[i] = suf[i + 1] + arr[i]

        mn_pre, mn_suf = pre[:], suf[:]
        for i in range(1, n):
            mn_pre[i] = min(mn_pre[i - 1], pre[i])
        for i in range(n - 2, -1, -1):
            mn_suf[i] = min(mn_suf[i + 1], suf[i])

        ans = 0
        for i in range(n):
            ans = max(ans, pre[i] - mn_pre[i])
            ans = max(ans, suf[i] - mn_suf[i])
    
        for i in range(1, n - 1):
            ans = max(ans, pre[n - 1] - arr[i] - mn_pre[i - 1] - mn_suf[i + 1])

        return ans