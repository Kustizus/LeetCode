class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        ans, ans1 = 0, len(nums)
        mp = [[] for _ in range(50000)]
        for i in range(len(nums)):
            mp[nums[i]].append(i)
            ans = max(ans, len(mp[nums[i]]))
        for x in nums:
            if len(mp[x]) == ans:
                ans1 = min(ans1, mp[x][-1] - mp[x][0] + 1)
        return ans1