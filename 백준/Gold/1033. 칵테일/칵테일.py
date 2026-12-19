import sys
from collections import deque
from fractions import Fraction
from math import gcd, lcm


def main():
    input = sys.stdin.readline
    n = int(input())
    graph = [[] for _ in range(n)]

    for _ in range(n - 1):
        a, b, p, q = map(int, input().split())
        # a:b = p:q 이므로 a -> b에는 q/p를 곱한다.
        graph[a].append((b, Fraction(q, p)))
        graph[b].append((a, Fraction(p, q)))

    ratios = [None] * n
    ratios[0] = Fraction(1, 1)
    queue = deque([0])

    while queue:
        current = queue.popleft()

        for neighbor, multiplier in graph[current]:
            if ratios[neighbor] is not None:
                continue

            ratios[neighbor] = ratios[current] * multiplier
            queue.append(neighbor)

    # 분모의 최소공배수로 모든 분수를 정수로 만든다.
    common_denominator = 1
    for ratio in ratios:
        common_denominator = lcm(common_denominator, ratio.denominator)

    amounts = [
        ratio.numerator * (common_denominator // ratio.denominator)
        for ratio in ratios
    ]

    # 전체 최대공약수로 나누어 최소 정수 비율을 만든다.
    common_divisor = 0
    for amount in amounts:
        common_divisor = gcd(common_divisor, amount)

    print(*(amount // common_divisor for amount in amounts))


if __name__ == "__main__":
    main()