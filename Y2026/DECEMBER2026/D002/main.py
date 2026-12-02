class Solution1:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        N = len(s)

        # indices that can be swapped (directly or through a chain) form a group
        # and the characters of a group can be arranged in any order
        parent = list(range(N))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]

            return x

        for a, b in pairs:
            parent[find(a)] = find(b)

        groups = {}
        for i in range(N):
            groups.setdefault(find(i), []).append(i)

        result = [""] * N

        # smallest string : the smallest characters of a group go to its smallest indices
        for indices in groups.values():
            characters = sorted(s[i] for i in indices)

            for index, character in zip(indices, characters):
                result[index] = character

        return "".join(result)

        # Complexity analysis
        # Time : O(N * Log(N) + P * alpha(N)), P = len(pairs)
        # Space : O(N)


def p1():
    # Problem 1 : POTD Leetcode 1202. Smallest String With Swaps - https://leetcode.com/problems/smallest-string-with-swaps/description/?envType=daily-question&envId=2026-12-02

    testcase = [
        ["dcab", [[0, 3], [1, 2]], "bacd"],
        ["dcab", [[0, 3], [1, 2], [0, 2]], "abcd"],
        ["cba", [[0, 1], [1, 2]], "abc"],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.smallestStringWithSwaps(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


from collections import deque


class Solution2:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        # code here

        N = len(adj)

        colored = [-1] * N
        queue = deque()

        queue.append((0, 0))
        colored[0] = 0

        while queue:
            node, curr_color = queue.popleft()
            next_color = int(not curr_color)

            for next_node in adj[node]:
                if colored[next_node] != -1:
                    if colored[next_node] != next_color:
                        return False

                    if colored[next_node] == next_color:
                        continue

                queue.append((next_node, next_color))
                colored[next_node] = next_color

        return True

        # Complexity analysis
        # Time : O(V + E)
        # Space : O(V + E)


def p2():
    # Problem 2 : POTD Geeksforgeeks Bipartite Graph - https://www.geeksforgeeks.org/problems/bipartite-graph/1

    testcase = [
        [[[1], [0, 2], [1]], True],
        [[[3, 2], [2], [0, 1, 3], [0, 2]], False],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.isBipartite(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


import heapq


class MedianFinder:

    def __init__(self):
        # lower half as a max heap (stored negated) and upper half as a min heap,
        # the lower half always has the same size or one more element than the upper half
        self.lower = []
        self.upper = []

    def addNum(self, num: int) -> None:
        # new value goes through the lower half, its largest value is then handed to the upper half
        heapq.heappush(self.lower, -num)
        heapq.heappush(self.upper, -heapq.heappop(self.lower))

        # rebalance so that the lower half is never smaller than the upper half
        if len(self.upper) > len(self.lower):
            heapq.heappush(self.lower, -heapq.heappop(self.upper))

    def findMedian(self) -> float:
        if len(self.lower) > len(self.upper):
            return float(-self.lower[0])

        return (-self.lower[0] + self.upper[0]) / 2

    # Complexity analysis
    # Time : O(Log(N)) per addNum, O(1) per findMedian
    # Space : O(N)


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()


def p3():
    # Problem 3 : NC150 Leetcode 295. Find Median from Data Stream - https://leetcode.com/problems/find-median-from-data-stream/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [
            ["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"],
            [[], [1], [2], [], [3], []],
            [None, None, None, 1.5, None, 2.0],
        ],
        [
            [
                "MedianFinder",
                "addNum",
                "findMedian",
                "addNum",
                "addNum",
                "addNum",
                "findMedian",
            ],
            [[], [-1], [], [-2], [-3], [-4], []],
            [None, None, -1.0, None, None, None, -2.5],
        ],
    ]

    for line in testcase:
        [operations, arguments, expected] = line

        # design problem : run every operation in order on one object
        obj = None
        result = []
        for operation, argument in zip(operations, arguments):
            if operation == "MedianFinder":
                obj = MedianFinder(*argument)
                result.append(None)
            else:
                result.append(getattr(obj, operation)(*argument))

        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 2 of December 2026

    p1()

    p2()

    p3()
