class Solution1:
    def resultingString(self, s: str) -> str:
        stack = []

        # removing the leftmost pair repeatedly gives the same result as a stack scan :
        # a new character either cancels the character on top of the stack or is pushed
        for ch in s:
            if stack:
                gap = abs(ord(stack[-1]) - ord(ch))

                # consecutive letters, 'a' and 'z' also count (gap 25)
                if gap == 1 or gap == 25:
                    stack.pop()
                    continue

            stack.append(ch)

        return "".join(stack)

        # Complexity analysis
        # Time : O(N)
        # Space : O(N)


def p1():
    # Problem 1 : POTD Leetcode 3561. Resulting String After Adjacent Removals - https://leetcode.com/problems/resulting-string-after-adjacent-removals/?envType=daily-question&envId=2026-12-05

    testcase = [
        ["abc", "c"],
        ["adcb", ""],
        ["zadb", "db"],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.resultingString(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def kosaraju(self, adj: list[list[int]]) -> int:
        V = len(adj)

        # first pass : vertices in the order their depth first search finishes (iterative)
        visited = [False] * V
        finish_order = []

        for start in range(V):
            if visited[start]:
                continue

            visited[start] = True
            stack = [(start, 0)]

            while stack:
                node, next_index = stack.pop()

                if next_index < len(adj[node]):
                    stack.append((node, next_index + 1))
                    neighbor = adj[node][next_index]

                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append((neighbor, 0))
                else:
                    finish_order.append(node)

        # second pass on the reversed graph, starting from the vertex that finished last :
        # every search then covers exactly one strongly connected component
        reverse = [[] for _ in range(V)]
        for node in range(V):
            for neighbor in adj[node]:
                reverse[neighbor].append(node)

        visited = [False] * V
        components = 0

        for start in reversed(finish_order):
            if visited[start]:
                continue

            components += 1
            visited[start] = True
            stack = [start]

            while stack:
                node = stack.pop()

                for neighbor in reverse[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append(neighbor)

        return components

        # Complexity analysis
        # Time : O(V + E)
        # Space : O(V + E)

    def countSCC(self, adj: list[list[int]]) -> int:
        # code here
        return self.kosaraju(adj)


def p2():
    # Problem 2 : POTD Geeksforgeeks Count Strongly Connected Components - https://www.geeksforgeeks.org/problems/strongly-connected-components-kosarajus-algo/1

    testcase = [
        [[[2, 3], [0], [1], [4], []], 3],
        [[[1], [2], [0]], 1],
        [[[], [], []], 3],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.countSCC(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def maxCoins(self, nums: list[int]) -> int:
        # virtual balloons worth 1 on both ends
        balloons = [1] + nums + [1]
        N = len(balloons)

        # dp[left][right] : most coins from bursting every balloon strictly between left and right.
        # Choose the balloon k burst LAST in that range : its neighbors are then left and right,
        # and the two sides are independent sub problems
        dp = [[0] * N for _ in range(N)]

        for length in range(2, N):
            for left in range(N - length):
                right = left + length

                for k in range(left + 1, right):
                    coins = (
                        dp[left][k]
                        + balloons[left] * balloons[k] * balloons[right]
                        + dp[k][right]
                    )

                    dp[left][right] = max(dp[left][right], coins)

        return dp[0][N - 1]

        # Complexity analysis
        # Time : O(N^3)
        # Space : O(N^2)


def p3():
    # Problem 3 : NC150 Leetcode 312. Burst Balloons - https://leetcode.com/problems/burst-balloons/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[3, 1, 5, 8], 167],
        [[1, 5], 10],
        [[7], 7],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.maxCoins(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 5 of December 2026

    p1()

    p2()

    p3()
