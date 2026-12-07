class Solution1:
    def minimumBuckets(self, hamsters: str) -> int:
        cells = list(hamsters)
        N = len(cells)
        buckets = 0

        for i in range(N):
            if cells[i] != "H":
                continue

            # already fed by a bucket placed on its left
            if i > 0 and cells[i - 1] == "B":
                continue

            # prefer the right side : that bucket may also feed the next hamster
            if i + 1 < N and cells[i + 1] == ".":
                cells[i + 1] = "B"
                buckets += 1
            elif i > 0 and cells[i - 1] == ".":
                cells[i - 1] = "B"
                buckets += 1
            else:
                return -1

        return buckets

        # Complexity analysis
        # Time : O(N)
        # Space : O(N)


def p1():
    # Problem 1 : POTD Leetcode 2086. Minimum Number of Food Buckets to Feed the Hamsters - https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/description/?envType=daily-question&envId=2026-12-07

    testcase = [
        ["H..H", 2],
        [".H.H.", 1],
        [".HHH.", -1],
        ["H", -1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.minimumBuckets(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def findCheapestCost(
        self, V: int, edges: list[list[int]], src: int, dst: int, k: int
    ) -> int:
        INF = float("inf")

        # at most k intermediate nodes means at most k + 1 edges
        # dist[v] : cheapest cost to reach v using the edges allowed so far
        dist = [INF] * V
        dist[src] = 0

        for _ in range(k + 1):
            # relax from a snapshot so each round extends paths by exactly one edge
            previous = dist[:]

            for u, v, w in edges:
                if previous[u] != INF and previous[u] + w < dist[v]:
                    dist[v] = previous[u] + w

        return int(dist[dst]) if dist[dst] != INF else -1

        # Complexity analysis
        # Time : O(k * E)
        # Space : O(V)


def p2():
    # Problem 2 : POTD Geeksforgeeks Shortest Path with at most k Nodes - https://www.geeksforgeeks.org/problems/shortest-path-with-at-most-k-nodes/1

    testcase = [
        [
            6,
            [[0, 1, 10], [1, 2, 20], [1, 3, 10], [2, 5, 30], [3, 4, 10], [4, 5, 10]],
            0,
            5,
            2,
            60,
        ],
        [3, [[0, 1, 10], [0, 2, 50], [1, 2, 10]], 0, 2, 1, 20],
        [3, [[0, 1, 10], [1, 2, 10]], 0, 2, 0, -1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.findCheapestCost(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0])

        # process cells from smallest to largest value : every strictly smaller neighbour
        # is already final when a cell is handled, so no recursion is needed
        order = sorted(((matrix[r][c], r, c) for r in range(ROWS) for c in range(COLS)))

        # longest[r][c] : longest increasing path ending at (r, c)
        longest = [[1] * COLS for _ in range(ROWS)]
        best = 1

        for value, r, c in order:
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc

                if 0 <= nr < ROWS and 0 <= nc < COLS and matrix[nr][nc] < value:
                    longest[r][c] = max(longest[r][c], longest[nr][nc] + 1)

            best = max(best, longest[r][c])

        return best

        # Complexity analysis
        # Time : O(R * C * log(R * C))
        # Space : O(R * C)


def p3():
    # Problem 3 : NC150 Leetcode 329. Longest Increasing Path in a Matrix - https://leetcode.com/problems/longest-increasing-path-in-a-matrix/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[[9, 9, 4], [6, 6, 8], [2, 1, 1]], 4],
        [[[3, 4, 5], [3, 2, 6], [2, 2, 1]], 4],
        [[[1]], 1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.longestIncreasingPath(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 7 of December 2026

    p1()

    p2()

    p3()
