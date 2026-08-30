class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        ans = -10 ** 9
        
        def dnq(l, r):
            nonlocal ans
            if l > r:
                return
            md = (l + r) // 2
            x, y, mx, my = 0, 0, 0, 0
            for i in range(md - 1, l - 1, - 1):
                x += nums[i]
                mx = max(mx, x)
            for i in range(md + 1, r + 1):
                y += nums[i]
                my = max(my, y)
            ans = max(ans, nums[md] + mx + my)
            dnq(l, md - 1)
            dnq(md + 1, r)
        dnq(0, len(nums) - 1)
        return ans