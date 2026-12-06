"""
This solution for the first part of problem.
Time Complexity is O(n^2), but you can modify 
solution for the second part which works in O(n) 
or similar time complexity.
"""


import sys
from collections import defaultdict, Counter, deque
from bisect import bisect_left, bisect_right
from math import gcd, lcm, isqrt

input = sys.stdin.readline

INF = 10**18
MOD = 10**9 + 7


def solve():
    n = 5000
    m = 1577
    adj = [[] for i in range(n)]
    for i in range(m):
        a,b = map(str, input().split('-'))
        a = int(a)
        b = list(map(int, b.split(',')))

        for x in b:
            adj[a].append(x)
            adj[x].append(a)

    def bfs(root):
        dist = [-1] * n
        dist[root] = 0
        q = deque()
        q.append(root)

        while len(q):
            cur = q.popleft()
            for nxt in adj[cur]:
                if dist[nxt] == -1:
                    dist[nxt] = dist[cur] + 1
                    q.append(nxt)

        return max(dist)

    mn = n*n
    ans = -1

    for i in range(n):
        if len(adj[i]):
            ca = bfs(i)
            if ca < mn:
                ans = i
                mn = ca

    print(ans)

def main():
    t = 1
    # t = int(input())

    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
