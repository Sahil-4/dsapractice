from collections import Counter, deque


class Solution1:
    def canBeSubsequence(self, s: str, t: str) -> bool:
        N, M = len(s), len(t)

        if N > M:
            return False

        # integer sentinels keep every list of ints : no match is represented by M + 1 for prefix
        # (larger than any valid length) and by -1 for suffix (smaller than any valid index)
        prefix = [0] * (N + 1)
        position = 0
        for i in range(N):
            while position < M and t[position] != s[i]:
                position += 1

            if position == M:
                for j in range(i + 1, N + 1):
                    prefix[j] = M + 1
                break

            position += 1
            prefix[i + 1] = position

        # prefix[i] : smallest length of a prefix of t that contains s[:i] as a subsequence
        # (greedy earliest matching)
        # suffix[i] : largest start index in t such that s[i:] is a subsequence of t[start:]
        # (greedy latest matching)
        suffix = [-1] * (N + 1)
        suffix[N] = M
        position = M - 1
        for i in range(N - 1, -1, -1):
            while position >= 0 and t[position] != s[i]:
                position -= 1

            if position < 0:
                break

            suffix[i] = position
            position -= 1

        # no replacement needed
        if prefix[N] <= M:
            return True

        # replace s[i] with any letter : it needs one free character of t between the matched
        # prefix s[:i] and the matched suffix s[i + 1:] (a sentinel never satisfies this)
        for i in range(N):
            if prefix[i] + 1 <= suffix[i + 1]:
                return True

        return False

        # Complexity analysis
        # Time : O(N + M)
        # Space : O(N)


def p1():
    # Problem 1 : POTD Leetcode 3983. Subsequence After One Replacement - https://leetcode.com/problems/subsequence-after-one-replacement/description/?envType=daily-question&envId=2026-12-11

    testcase = [
        ["cat", "chat", True],
        ["plane", "apple", False],
        ["abc", "xbc", True],
        ["abc", "xyz", False],
        ["bb", "ab", True],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.canBeSubsequence(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def diameter(self, V: int, adj: list[list[int]]) -> int:
        def bfs(root: int) -> tuple[list[int], list[int], list[int]]:
            dist = [-1] * V
            parent = [-1] * V
            dist[root] = 0
            order = [root]

            for node in order:
                for neighbour in adj[node]:
                    if dist[neighbour] == -1:
                        dist[neighbour] = dist[node] + 1
                        parent[neighbour] = node
                        order.append(neighbour)

            return dist, parent, order

        # double sweep : the farthest vertex from any vertex is one end of a long path,
        # and the farthest vertex from that end gives a lower bound on the diameter
        dist, _, order = bfs(0)
        end = order[-1]
        dist, parent, order = bfs(end)
        far = order[-1]
        lower = dist[far]

        # a tree has exactly V - 1 edges, and then the double sweep is exact
        if sum(len(neighbours) for neighbours in adj) == 2 * (V - 1):
            return lower

        # general graph, iFUB (iterative Fringe Upper Bound) :
        # root a search at the middle of the long path found above
        middle = far
        for _ in range(lower // 2):
            middle = parent[middle]

        dist, _, order = bfs(middle)
        top = dist[order[-1]]
        lower = max(lower, top)

        # vertices grouped by their distance from the middle vertex
        levels: list[list[int]] = [[] for _ in range(top + 1)]
        for node in order:
            levels[dist[node]].append(node)

        # a pair of vertices that are both within distance i - 1 of the middle is at most
        # 2 * (i - 1) apart, so only vertices in deeper levels can still raise the answer :
        # check them from the deepest level up and stop as soon as the bound is reached
        for level in range(top, 0, -1):
            if lower >= 2 * level:
                return lower

            for node in levels[level]:
                node_dist, _, node_order = bfs(node)
                lower = max(lower, node_dist[node_order[-1]])

                if lower >= 2 * level:
                    return lower

            if lower > 2 * (level - 1):
                return lower

        return lower

        # Complexity analysis
        # Time : O(V + E) for a tree, and O(V * (V + E)) worst case for a general graph
        # (typically only a few extra searches)
        # Space : O(V)


def p2():
    # Problem 2 : POTD Geeksforgeeks Graph Diameter - https://www.geeksforgeeks.org/problems/diameter-of-a-graph/1

    testcase = [
        [5, [[1], [0, 2], [1, 3], [2, 4], [3]], 4],
        [4, [[1, 2, 3], [0], [0], [0]], 2],
        [1, [[]], 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.diameter(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        count = Counter(hand)

        # the smallest remaining card must start a group, so start groups in increasing order
        for card in sorted(count):
            need = count[card]

            if need == 0:
                continue

            for next_card in range(card, card + groupSize):
                if count[next_card] < need:
                    return False

                count[next_card] -= need

        return True

        # Complexity analysis
        # Time : O(N log N + N * W) in the worst case, where W = groupSize
        # Space : O(N)


def p3():
    # Problem 3 : NC150 Leetcode 846. Hand of Straights - https://leetcode.com/problems/hand-of-straights/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[1, 2, 3, 6, 2, 3, 4, 7, 8], 3, True],
        [[1, 2, 3, 4, 5], 4, False],
        [[1, 1, 2, 2, 3, 3], 3, True],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.isNStraightHand(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


class Solution4:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF

        # xor adds without carry, and (and << 1) is the carry : repeat until no carry is left.
        # Python integers are unbounded, so keep only the low 32 bits with a mask
        while b & MASK:
            a, b = (a ^ b) & MASK, ((a & b) << 1) & MASK

        # b is 0 in the low 32 bits : a holds the answer, and a set sign bit means a negative
        # value, which ~(a ^ MASK) recovers
        return a if a < 2**31 else ~(a ^ MASK)

        # Complexity analysis
        # Time : O(1) (at most 32 iterations)
        # Space : O(1)


def p4():
    # Problem 4 : NC150 Leetcode 371. Sum of Two Integers - https://leetcode.com/problems/sum-of-two-integers/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [1, 2, 3],
        [2, 3, 5],
        [-1, 1, 0],
        [-2, -3, -5],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s4 = Solution4()
        result = s4.getSum(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P4): result={result}")


if __name__ == "__main__":
    # Day 11 of December 2026

    p1()

    p2()

    p3()

    p4()
