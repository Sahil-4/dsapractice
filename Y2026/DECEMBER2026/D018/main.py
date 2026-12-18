import heapq


class Solution1:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        N = len(nums)

        prefix_nums = [0] * (N + 1)
        prefix_cost = [0] * (N + 1)
        for i in range(N):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        # the i-th subarray pays k * i * (its cost sum). Adding up i * (cost sum) over all subarrays
        # equals adding up, for each subarray start, the cost sum from that start to the end of the
        # array, so the part of the price that depends on the subarray number can be charged
        # when a subarray starts and the number of earlier subarrays no longer matters.
        # dp[r] : cheapest way to split the first r elements
        dp = [float("inf")] * (N + 1)
        dp[0] = 0

        for r in range(1, N + 1):
            for l in range(r):
                subarray_cost = prefix_cost[r] - prefix_cost[l]
                extra = k * (prefix_cost[N] - prefix_cost[l])

                dp[r] = min(dp[r], dp[l] + prefix_nums[r] * subarray_cost + extra)

        return dp[N]

        # Complexity analysis
        # Time : O(N^2)
        # Space : O(N)


def p1():
    # Problem 1 : POTD Leetcode 3500. Minimum Cost to Divide Array Into Subarrays - https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/description/?envType=daily-question&envId=2026-12-18

    testcase = [
        [[3, 1, 4], [4, 6, 6], 1, 110],
        [[4, 8, 5, 1, 14, 2, 2, 12, 1], [7, 2, 8, 4, 2, 2, 1, 1, 2], 7, 985],
        [[5], [2], 3, 16],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.minimumCost(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def shortestPath(
        self, adj: list[list[list[int]]], src: int, dest: int
    ) -> list[int]:
        # vertices are numbered from 1, so vertex u keeps its edges in adj[u - 1]
        V = len(adj)

        # shortest distance from every vertex to dest
        dist = [float("inf")] * (V + 1)
        dist[dest] = 0
        heap: list = [(0, dest)]

        while heap:
            d, node = heapq.heappop(heap)

            if d > dist[node]:
                continue

            for neighbor, weight in adj[node - 1]:
                if d + weight < dist[neighbor]:
                    dist[neighbor] = d + weight
                    heapq.heappush(heap, (dist[neighbor], neighbor))

        if dist[src] == float("inf"):
            return [-1]

        # walk from src : always step to the smallest vertex that stays on a shortest path
        path = [src]
        node: int = src

        while node != dest:
            best = -1

            for neighbor, weight in adj[node - 1]:
                if weight + dist[neighbor] == dist[node]:
                    if best == -1 or neighbor < best:
                        best = neighbor

            node = best
            path.append(node)

        return path

        # Complexity analysis
        # Time : O((V + E) log V)
        # Space : O(V)


def p2():
    # Problem 2 : POTD Geeksforgeeks Shortest Path from Source to Destination - https://www.geeksforgeeks.org/problems/shortest-path-in-weighted-undirected-graph/1

    testcase = [
        [
            [
                [[2, 2], [4, 1]],
                [[1, 2], [5, 5], [3, 4]],
                [[2, 4], [4, 3], [5, 1]],
                [[1, 1], [3, 3]],
                [[2, 5], [3, 1]],
            ],
            1,
            5,
            [1, 4, 3, 5],
        ],
        # vertices 1 and 3 are not connected
        [[[[2, 4]], [[1, 4]], []], 1, 3, [-1]],
        # 1 to 2 costs 3 directly and 3 through vertex 3 : the smaller vertex list wins
        [[[[2, 3], [3, 1]], [[1, 3], [3, 2]], [[1, 1], [2, 2]]], 1, 2, [1, 2]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.shortestPath(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        # ways[s] : number of sign choices so far that add up to s
        ways = {0: 1}

        for num in nums:
            next_ways = {}

            for total, count in ways.items():
                next_ways[total + num] = next_ways.get(total + num, 0) + count
                next_ways[total - num] = next_ways.get(total - num, 0) + count

            ways = next_ways

        return ways.get(target, 0)

        # Complexity analysis
        # Time : O(N * S) where S = sum(nums)
        # Space : O(S)


def p3():
    # Problem 3 : NC150 Leetcode 494. Target Sum - https://leetcode.com/problems/target-sum/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[1, 1, 1, 1, 1], 3, 5],
        [[1], 1, 1],
        [[1], 2, 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.findTargetSumWays(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 18 of December 2026

    p1()

    p2()

    p3()
