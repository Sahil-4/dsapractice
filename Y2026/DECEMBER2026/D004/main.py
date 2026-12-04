from bisect import bisect_left
from collections import deque


class Solution1:
    def firstMatchingIndex(self, s: str) -> int:
        N = len(s)

        for i in range(N):
            if s[i] == s[N - i - 1]:
                return i

        return -1

        # Complexity analysis
        # Time : O(N)
        # Space : O(1)


def p1():
    # Problem 1 : POTD Leetcode 3884. First Matching Character From Both Ends - https://leetcode.com/problems/first-matching-character-from-both-ends/?envType=daily-question&envId=2026-12-04

    testcase = [
        ["abcacbd", 1],
        ["abc", 1],
        ["abcdab", -1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.firstMatchingIndex(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        # code here
        V = len(adj)

        indegree = [0] * V
        for node in range(V):
            for neighbor in adj[node]:
                indegree[neighbor] += 1

        # Kahn's algorithm : repeatedly remove vertices with no incoming edge,
        # the vertices of a cycle never reach in degree 0, so they are never removed
        queue = deque(node for node in range(V) if indegree[node] == 0)
        removed = 0

        while queue:
            node = queue.popleft()
            removed += 1

            for neighbor in adj[node]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        return removed < V

        # Complexity analysis
        # Time : O(V + E)
        # Space : O(V)


def p2():
    # Problem 2 : POTD Geeksforgeeks Directed Graph Cycle - https://www.geeksforgeeks.org/problems/detect-cycle-in-a-directed-graph/1

    testcase = [
        [[[1], [2], [0, 3], []], True],
        [[[1, 2], [2], [3], []], False],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.isCyclic(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def lengthOfLIS(self, nums: list[int]) -> int:
        # tails[i] : smallest possible last value of an increasing subsequence of length i + 1,
        # tails is always sorted so each number is placed with a binary search
        tails = []

        for num in nums:
            position = bisect_left(tails, num)

            if position == len(tails):
                tails.append(num)
            else:
                tails[position] = num

        return len(tails)

        # Complexity analysis
        # Time : O(N Log(N))
        # Space : O(N)


def p3():
    # Problem 3 : NC150 Leetcode 300. Longest Increasing Subsequence - https://leetcode.com/problems/longest-increasing-subsequence/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[10, 9, 2, 5, 3, 7, 101, 18], 4],
        [[0, 1, 0, 3, 2, 3], 4],
        [[7, 7, 7, 7, 7, 7, 7], 1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.lengthOfLIS(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


class Solution4:
    def maxProfit(self, prices: list[int]) -> int:
        # three states at the end of a day :
        # hold : best profit while holding a share
        # sold : best profit when the share was sold today (tomorrow is a cooldown)
        # rest : best profit holding nothing and free to buy
        hold = -prices[0]
        sold = 0
        rest = 0

        for price in prices[1:]:
            hold, sold, rest = (
                max(hold, rest - price),
                hold + price,
                max(rest, sold),
            )

        return max(sold, rest)

        # Complexity analysis
        # Time : O(N)
        # Space : O(1)


def p4():
    # Problem 4 : NC150 Leetcode 309. Best Time to Buy and Sell Stock with Cooldown - https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[1, 2, 3, 0, 2], 3],
        [[1], 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s4 = Solution4()
        result = s4.maxProfit(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P4): result={result}")


if __name__ == "__main__":
    # Day 4 of December 2026

    p1()

    p2()

    p3()

    p4()
