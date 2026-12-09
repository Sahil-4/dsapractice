import heapq
from collections import defaultdict


class Solution1:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # allowed[c] : characters of s that a character c of sub may turn into
        allowed = defaultdict(set)
        for old, new in mappings:
            allowed[old].add(new)

        N, M = len(s), len(sub)

        # each character of sub is replaced at most once, so every position is checked
        # independently : it matches when equal or when a mapping turns it into the character of s
        for start in range(N - M + 1):
            for offset in range(M):
                actual = s[start + offset]
                wanted = sub[offset]

                if actual != wanted and actual not in allowed[wanted]:
                    break
            else:
                return True

        return False

        # Complexity analysis
        # Time : O(N * M + K) where K = len(mappings)
        # Space : O(K)


def p1():
    # Problem 1 : POTD Leetcode 2301. Match Substring After Replacement - https://leetcode.com/problems/match-substring-after-replacement/description/?envType=daily-question&envId=2026-12-09

    testcase = [
        ["fool3e7bar", "leet", [["e", "3"], ["t", "7"], ["t", "8"]], True],
        ["fooleetbar", "f00l", [["o", "0"]], False],
        [
            "Fool33tbaR",
            "leetd",
            [["e", "3"], ["t", "7"], ["t", "8"], ["d", "b"], ["p", "b"]],
            True,
        ],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.matchReplacement(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        # every undirected edge once
        V = len(adj)
        edges = [(u, v, w) for u in range(V) for v, w in adj[u] if u < v]

        best = float("inf")

        # a minimum weight cycle contains some edge (u, v, w) : it is that edge plus the
        # shortest path from u to v that does not use the edge itself
        for u, v, w in edges:
            dist = [float("inf")] * V
            dist[u] = 0
            heap: list[tuple[float, int]] = [(0, u)]

            while heap:
                d, node = heapq.heappop(heap)

                # cannot beat the best cycle found so far
                if d + w >= best:
                    break

                if d > dist[node]:
                    continue

                if node == v:
                    best = min(best, d + w)
                    break

                for neighbor, weight in adj[node]:
                    # skip the removed edge in both directions
                    if (node == u and neighbor == v and weight == w) or (
                        node == v and neighbor == u and weight == w
                    ):
                        continue

                    if d + weight < dist[neighbor]:
                        dist[neighbor] = d + weight
                        heapq.heappush(heap, (dist[neighbor], neighbor))

        return int(best) if best != float("inf") else -1

        # Complexity analysis
        # Time : O(E * (V + E) log V)
        # Space : O(V + E)


def p2():
    # Problem 2 : POTD Geeksforgeeks Minimum Weight Cycle - https://www.geeksforgeeks.org/problems/minimum-weight-cycle/1

    testcase = [
        [[[[1, 1], [2, 3]], [[0, 1], [2, 2]], [[1, 2], [0, 3]]], 6],
        [[[[1, 4]], [[0, 4], [2, 5]], [[1, 5]]], -1],
        [
            [
                [[1, 1], [3, 1], [2, 5]],
                [[0, 1], [2, 1]],
                [[1, 1], [3, 1], [0, 5]],
                [[2, 1], [0, 1]],
            ],
            4,
        ],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.findMinCycle(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def countBits(self, n: int) -> list[int]:
        # bits[i] = bits of i with the last bit dropped, plus that last bit
        bits = [0] * (n + 1)

        for i in range(1, n + 1):
            bits[i] = bits[i >> 1] + (i & 1)

        return bits

        # Complexity analysis
        # Time : O(N)
        # Space : O(N) for the output


def p3():
    # Problem 3 : NC150 Leetcode 338. Counting Bits - https://leetcode.com/problems/counting-bits/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [2, [0, 1, 1]],
        [5, [0, 1, 1, 2, 1, 2]],
        [0, [0]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.countBits(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 9 of December 2026

    p1()

    p2()

    p3()
