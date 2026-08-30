class Solution:
    def findLucky(self, arr: List[int]) -> int:
        count = [0] * 501
        for x in arr:
            count[x] += 1
        for i in range(500, 0, -1):
            if count[i] == i:
                return i
        return -1