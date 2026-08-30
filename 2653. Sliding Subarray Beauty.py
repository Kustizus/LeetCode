class Solution:
    def getSubarrayBeauty(self, nums: List[int], k: int, x: int) -> List[int]:
        n = len(nums)
        for i in range(n):
            nums[i] += 50
        count = [0] * 101
        for i in range(k - 1):
            count[nums[i]] += 1
        ans = []
        for i in range(k - 1, n):
            count[nums[i]] += 1
            d = sum(count[:50])
            if d < x:
                ans.append(0)
            else:
                d = 0
                for j in range(50):
                    d += count[j]
                    if d >= x:
                        ans.append(j - 50)
                        break
            count[nums[i - k + 1]] -= 1
        return ans