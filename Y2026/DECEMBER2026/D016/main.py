import heapq


class Solution1:
    def longestSubarray(self, nums: list[int]) -> int:
        N = len(nums)

        # left[i] : length of the non decreasing run that ends at i
        left = [1] * N
        for i in range(1, N):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1

        # right[i] : length of the non decreasing run that starts at i
        right = [1] * N
        for i in range(N - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # no replacement needed
        longest = max(left)

        # replace nums[i] with any value
        for i in range(N):
            # it can always continue the run on its left
            if i > 0:
                longest = max(longest, left[i - 1] + 1)

            # it can always start the run on its right
            if i < N - 1:
                longest = max(longest, right[i + 1] + 1)

            # it can join both runs if the left neighbor is not above the right neighbor
            if 0 < i < N - 1 and nums[i - 1] <= nums[i + 1]:
                longest = max(longest, left[i - 1] + 1 + right[i + 1])

        return longest

        # Complexity analysis
        # Time : O(N)
        # Space : O(N)


def p1():
    # Problem 1 : POTD Leetcode 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element - https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/description/?envType=daily-question&envId=2026-12-16

    testcase = [
        [[1, 2, 3, 1, 2], 4],
        [[2, 2, 2, 2, 2], 5],
        [[1, 5, 2, 3], 4],
        [[5, 4, 3, 2, 1], 2],
        [[7], 1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.longestSubarray(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def isEulerCircuit(self, adj: list[list[int]]) -> int:
        V = len(adj)
        # all edges must lie in one connected piece : walk from a vertex that has an edge
        start = -1
        for node in range(V):
            if adj[node]:
                start = node
                break

        # no edges at all : the empty walk is a circuit
        if start == -1:
            return 2

        seen = [False] * V
        seen[start] = True
        stack = [start]

        while stack:
            node = stack.pop()

            for neighbor in adj[node]:
                if not seen[neighbor]:
                    seen[neighbor] = True
                    stack.append(neighbor)

        for node in range(V):
            if adj[node] and not seen[node]:
                return 0

        # count the vertices with an odd number of edges
        odd = sum(1 for node in range(V) if len(adj[node]) % 2 == 1)

        if odd == 0:
            return 2

        if odd == 2:
            return 1

        return 0

        # Complexity analysis
        # Time : O(V + E)
        # Space : O(V)


def p2():
    # Problem 2 : POTD Geeksforgeeks Euler Circuit and Path - https://www.geeksforgeeks.org/problems/euler-circuit-and-path/1

    testcase = [
        [[[1, 2], [0, 2], [0, 1]], 2],
        [[[1], [0, 2], [1]], 1],
        [[[1, 2, 3], [0], [0], [0]], 0],
        [[[1], [0], [3], [2]], 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.isEulerCircuit(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:
        intervals = sorted(intervals)

        result = {}
        heap = []  # (size, end) of every interval that has started
        i = 0

        # answer the queries from smallest to largest, adding intervals as they start
        for query in sorted(queries):
            while i < len(intervals) and intervals[i][0] <= query:
                start, end = intervals[i]
                heapq.heappush(heap, (end - start + 1, end))
                i += 1

            # intervals that already ended can never contain this query or any later one
            while heap and heap[0][1] < query:
                heapq.heappop(heap)

            result[query] = heap[0][0] if heap else -1

        return [result[query] for query in queries]

        # Complexity analysis
        # Time : O((N + Q) log (N + Q))
        # Space : O(N + Q)


def p3():
    # Problem 3 : NC150 Leetcode 1851. Minimum Interval to Include Each Query - https://leetcode.com/problems/minimum-interval-to-include-each-query/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5], [3, 3, 1, 4]],
        [[[2, 3], [2, 5], [1, 8], [20, 25]], [2, 19, 5, 22], [2, -1, 4, 6]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.minInterval(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 16 of December 2026

    p1()

    p2()

    p3()
