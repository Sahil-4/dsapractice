import heapq
from collections import defaultdict


class Solution1:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        N = len(nums)
        total = sum(nums)

        prefix = 0
        best_difference = float("inf")
        best_index = 0

        for i in range(N):
            prefix += nums[i]

            left = prefix // (i + 1)
            # the average of zero elements is 0
            right = (total - prefix) // (N - i - 1) if i < N - 1 else 0

            difference = abs(left - right)

            # strict comparison keeps the smallest index on ties
            if difference < best_difference:
                best_difference = difference
                best_index = i

        return best_index

        # Complexity analysis
        # Time : O(N)
        # Space : O(1)


def p1():
    # Problem 1 : POTD Leetcode 2256. Minimum Average Difference - https://leetcode.com/problems/minimum-average-difference/description/?envType=daily-question&envId=2026-12-08

    testcase = [
        [[2, 5, 3, 9, 5, 3], 3],
        [[0], 0],
        [[4, 2, 0], 2],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.minimumAverageDifference(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        # Prim's algorithm : grow the tree from vertex 0, always taking the cheapest edge
        # that leaves it
        V = len(adj)
        in_tree = [False] * V
        heap = [(0, 0)]
        total = 0

        while heap:
            weight, node = heapq.heappop(heap)

            if in_tree[node]:
                continue

            in_tree[node] = True
            total += weight

            for neighbor, edge_weight in adj[node]:
                if not in_tree[neighbor]:
                    heapq.heappush(heap, (edge_weight, neighbor))

        return total

        # Complexity analysis
        # Time : O(E log E)
        # Space : O(V + E)


def p2():
    # Problem 2 : POTD Geeksforgeeks Minimum Spanning Tree - https://www.geeksforgeeks.org/problems/minimum-spanning-tree/1

    testcase = [
        [[[[1, 5], [2, 1]], [[0, 5], [2, 3]], [[0, 1], [1, 3]]], 4],
        [[[]], 0],
        [[[[1, 2]], [[0, 2], [2, 3]], [[1, 3], [3, 1]], [[2, 1]]], 6],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.primMST(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        graph = defaultdict(list)

        # sort destinations in reverse so pop() always yields the lexically smallest one
        for source, destination in sorted(tickets, reverse=True):
            graph[source].append(destination)

        # Hierholzer's algorithm : an airport is added to the route only once it has no unused
        # tickets left, so the route is built backwards
        route = []
        stack = ["JFK"]

        while stack:
            airport = stack[-1]

            if graph[airport]:
                stack.append(graph[airport].pop())
            else:
                route.append(stack.pop())

        return route[::-1]

        # Complexity analysis
        # Time : O(E log E)
        # Space : O(E)


def p3():
    # Problem 3 : NC150 Leetcode 332. Reconstruct Itinerary - https://leetcode.com/problems/reconstruct-itinerary/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [
            [["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]],
            ["JFK", "MUC", "LHR", "SFO", "SJC"],
        ],
        [
            [
                ["JFK", "SFO"],
                ["JFK", "ATL"],
                ["SFO", "ATL"],
                ["ATL", "JFK"],
                ["ATL", "SFO"],
            ],
            ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"],
        ],
        [
            [["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]],
            ["JFK", "NRT", "JFK", "KUL"],
        ],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.findItinerary(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 8 of December 2026

    p1()

    p2()

    p3()
