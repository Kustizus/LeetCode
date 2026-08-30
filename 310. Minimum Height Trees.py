class Solution(object):
    def findMinHeightTrees(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: List[int]
        """
        
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        
        def cal_dist(q):
            vs, dist = [False] * n, [0] * n
            for x in q:
                vs[x] = True

            while q:
                u = q.pop()
                for v in g[u]:
                    if not vs[v]:
                        vs[v] = True
                        dist[v] = dist[u] + 1
                        q.append(v)
            
            return dist.index(max(dist)), max(dist), dist

        u, _, _ = cal_dist([0])
        v, _, dist = cal_dist([u])
        _, _, dist1 = cal_dist([v])
        mx, ans = max(dist), []
        for i in range(n):
            dist[i] = max(dist[i], dist1[i])
        for i in range(n):
            if not mx & 1:
                if dist[i] == mx // 2:
                    ans.append(i)
            else:
                if dist[i] == mx // 2 or dist[i] == mx // 2 + 1:
                    ans.append(i)
        return ans
