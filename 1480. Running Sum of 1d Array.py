class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        s = 0
        ans = []
        for x in nums:
            s += x
            ans.append(s)
        return ans