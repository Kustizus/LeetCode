class Solution(object):
    def candy(self, ratings):
        """
        :type ratings: List[int]
        :rtype: int
        """
        
        n = len(ratings)
        candies = [0] * n
        p = [1] * n
        for i in range(1, n):
            if ratings[i] > ratings[i - 1]:
                p[i] = p[i - 1] + 1
            elif ratings[i] < ratings[i - 1]:
                p[i] = p[i - 1] - 1

        ST = [0] * (4 * n)

        def mer(a, b):
            if p[a] < p[b]:
                return a
            else:
                return b

        def build(node, start, end):
            if start == end:
                ST[node] = start
            else:
                mid = (start + end) // 2
                build(2 * node + 1, start, mid)
                build(2 * node + 2, mid + 1, end)
                ST[node] = mer(ST[2 * node + 1], ST[2 * node + 2])

        build(0, 0, n - 1)

        def query(node, start, end, l, r):
            if r < start or end < l:
                return -1
            if l <= start and end <= r:
                return ST[node]
            mid = (start + end) // 2
            left = query(2 * node + 1, start, mid, l, r)
            right = query(2 * node + 2, mid + 1, end, l, r)
            if left == -1:
                return right
            if right == -1:
                return left
            return mer(left, right)

        def f(l, r):
            if l > r:
                return
            post = query(0, 0, n - 1, l, r)
            candies[post] = 1
            for i in range(post - 1, l - 1, -1):
                if ratings[i] > ratings[i + 1]:
                    candies[i] = candies[i + 1] + 1
                else:
                    f(l, i)
                    break
            for i in range(post + 1, r + 1):
                if ratings[i] > ratings[i - 1]:
                    candies[i] = candies[i - 1] + 1
                else:
                    f(i, r)
                    break
            
        index = 0
        for i in range(1, n):
            if ratings[i] == ratings[i - 1]:
                f(index, i - 1)
                index = i
        f(index, n - 1)

        return sum(candies)

ratings = [1,3,4,5,2]
solution = Solution()
result = solution.candy(ratings)
print(result)  # Output: 11