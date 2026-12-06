import sys
from collections import defaultdict, Counter, deque
from bisect import bisect_left, bisect_right
from math import gcd, lcm, isqrt

input = sys.stdin.readline

INF = 10**18
MOD = 10**9 + 7

def apply(x: int, op: str):
    if op == "[bksp]":
        if len(str(x)) == 1:
            return int(0)
        else:
            return int(int(str(x)[:-1]))
    elif op == "[oct]":
        return int(int(oct(x)[2:]))
    elif "*" in op:
        return int(x * int(op[2:-1]))
    elif "/" in op:
        return int(x // int(op[2:-1]))
    elif "->" in op:
        temp = str(x).replace(op[1], op[-2])
        return int(int(temp))
    else:
        return int(int(str(x)+op[1:-1]))

maxA = 10000

def solve():
    ops = input().split()
    dist = [-1] * maxA

    q = deque()
    q.append(0)
    dist[0] = 0 

    while len(q):
        cur = q.popleft()
        for x in ops:
            nxt = apply(cur, x)
            if nxt < maxA and dist[nxt] == -1:
                dist[nxt] = dist[cur] + 1
                q.append(nxt)

    s = 0
    for i in range(maxA):
        s += (dist[i] >= 0) * i
        # for the first part replace that line with s += (0<=dist[i]<=3) * i

    print(s)


def main():
    t = 1
    # t = int(input())

    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
