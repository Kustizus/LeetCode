class Solution:
    def canJump(self, nums: List[int]) -> bool:
        mx = 0
        for i in range(len(nums)):
            if i <= mx:
                mx = max(mx, i + nums[i])
            else:
                return False
        return True    