class Solution:
    def lexicographicallySmallestArray(self, nums: List[int], limit: int) -> List[int]:
        n, mp = len(nums), {}
        arr, v = nums[:], [[] for _ in range(len(nums))]
        arr.sort()
        for i in range(n):
            if not i or arr[i] - arr[i - 1] > limit:
                mp[arr[i]] = i
            else:
                mp[arr[i]] = mp[arr[i - 1]]
            v[mp[arr[i]]].append(arr[i])
        for i in range(n):
            v[i].sort(reverse = True)
        for i in range(n):
            nums[i] = v[mp[nums[i]]].pop()
        return nums