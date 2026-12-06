from collections import defaultdict, deque


class Solution1:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        balance = defaultdict(int)  # out degree minus in degree

        for start, end in pairs:
            graph[start].append(end)
            balance[start] += 1
            balance[end] -= 1

        # an Eulerian path starts at the node with one extra outgoing edge (if any),
        # otherwise every node is balanced and the path is a circuit : any node with edges works
        start_node = pairs[0][0]
        for node, diff in balance.items():
            if diff == 1:
                start_node = node
                break

        # Hierholzer's algorithm (iterative) : walk edges until stuck, the node where we get
        # stuck is the end of the path, so nodes are appended in reverse order
        path = []
        stack = [start_node]

        while stack:
            node = stack[-1]

            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        path.reverse()

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]

        # Complexity analysis
        # Time : O(N)
        # Space : O(N)


def p1():
    # Problem 1 : POTD Leetcode 2097. Valid Arrangement of Pairs - https://leetcode.com/problems/valid-arrangement-of-pairs/description/?envType=daily-question&envId=2026-12-06

    testcase = [
        [[[5, 1], [4, 5], [11, 9], [9, 4]], [[11, 9], [9, 4], [4, 5], [5, 1]]],
        [[[1, 3], [3, 2], [2, 1]], [[1, 3], [3, 2], [2, 1]]],
        [[[1, 2], [1, 3], [2, 1]], [[1, 2], [2, 1], [1, 3]]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.validArrangement(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        V = len(adj)
        result = [[] for _ in range(V)]

        # search forward from every vertex u in increasing order : each vertex reached
        # has u as an ancestor, and the lists therefore come out already sorted
        for source in range(V):
            visited = [False] * V
            visited[source] = True
            queue = deque([source])

            while queue:
                node = queue.popleft()

                for neighbor in adj[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        result[neighbor].append(source)
                        queue.append(neighbor)

        return result

        # Complexity analysis
        # Time : O(V * (V + E))
        # Space : O(V^2) for the output


def p2():
    # Problem 2 : POTD Geeksforgeeks Ancestor Nodes in DAG - https://www.geeksforgeeks.org/problems/ancestor-nodes-in-dag/1

    testcase = [
        [[[1], [2], [3], [4], []], [[], [0], [0, 1], [0, 1, 2], [0, 1, 2, 3]]],
        [[[2], [2], [3], []], [[], [], [0, 1], [0, 1, 2]]],
        [[[], [], []], [[], [], []]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.findAncestors(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def coinChange(self, coins: list[int], amount: int) -> int:
        INF = amount + 1

        # dp[a] : fewest coins that sum to a
        dp = [0] + [INF] * amount

        for a in range(1, amount + 1):
            for coin in coins:
                if coin <= a and dp[a - coin] + 1 < dp[a]:
                    dp[a] = dp[a - coin] + 1

        return dp[amount] if dp[amount] != INF else -1

        # Complexity analysis
        # Time : O(amount * len(coins))
        # Space : O(amount)


def p3():
    # Problem 3 : NC150 Leetcode 322. Coin Change - https://leetcode.com/problems/coin-change/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[1, 2, 5], 11, 3],
        [[2], 3, -1],
        [[1], 0, 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.coinChange(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 6 of December 2026

    p1()

    p2()

    p3()
