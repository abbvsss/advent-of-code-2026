import sys
from collections import defaultdict, Counter, deque
from bisect import bisect_left, bisect_right
from math import gcd, lcm, isqrt
from itertools import permutations

input = sys.stdin.readline

INF = 10**18
MOD = 10**9 + 7


def solve():
    n = 5000
    m = 1577

    cord1 = (47, 30)
    cord2 = (29, 59)
    cord3 = (56, 35)

    cords = [cord1, cord2, cord3]

    adj = [[] for i in range(n)]
    for i in range(m):
        a,b = map(str, input().split('-'))
        a = int(a)
        b = list(map(int, b.split(',')))

        for x in b:
            adj[a].append(x)
            adj[x].append(a)


    corners = []
    for i in range(n):
        adj[i] = list(set(adj[i])) # idk mb it should contain duplicates just for safety
        if len(adj[i]) == 2:
            corners.append(i)

    assert(len(corners) == 4)

    D = [[] for _ in range(n)] 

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

        return dist

    for i in corners:
        D[i] = bfs(i)

    N = n
    for i in corners:
        for j in corners:
            if i != j:
                N = min(N, D[i][j] + 1)

    A = corners[0]
    B = -1
    C = -1
    for c in corners[1:]:
        if D[A][c] == N - 1:
            if B == -1:
                B = c
            else:
                C = c

    assert(B != -1 and C != -1)

    loc = [(-1, -1) for _ in range(n)]
    for i in range(n):
        if len(adj[i]) == 0:
            continue
        y = D[A][i] + D[B][i] - N + 3
        y //= 2

        x = D[A][i] + D[C][i] - N + 3
        x //= 2

        loc[i] = (y, x)

    def tr(p, swap, sy, sx):
        a, b = p
        if swap:
            a, b = b, a
        return (a * sy, b * sx)

    found = False

    for swap in range(2):
        for sy in (1, -1):
            for sx in (1, -1):
                t1 = tr(loc[1], swap, sy, sx)
                off = (cords[0][0] - t1[0], cords[0][1] - t1[1])

                flag = True

                for j in range(1, 3):
                    t = tr(loc[j + 1], swap, sy, sx)
                    t = (t[0] + off[0], t[1] + off[1])
                    if t != cords[j]:
                        flag = False
                        break

                if flag:
                    t = tr(loc[2026], swap, sy, sx)
                    print((t[0] + off[0], t[1] + off[1]))
                    found = True
                    break
            if found:
                break
        if found:
            break

    assert found


            

def main():
    t = 1
    # t = int(input())

    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
