from collections import deque


class Solution1:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        ROWS = len(land)
        COLS = len(land[0])

        groups = []

        for r in range(ROWS):
            for c in range(COLS):
                if land[r][c] == 0:
                    continue

                # only the top left cell of a group has no farmland above it and none on its left
                if r > 0 and land[r - 1][c] == 1:
                    continue
                if c > 0 and land[r][c - 1] == 1:
                    continue

                # the group is a rectangle : walk down and right to find the bottom right corner
                bottom = r
                while bottom + 1 < ROWS and land[bottom + 1][c] == 1:
                    bottom += 1

                right = c
                while right + 1 < COLS and land[r][right + 1] == 1:
                    right += 1

                groups.append([r, c, bottom, right])

        return groups

        # Complexity analysis
        # Time : O(R * C)
        # Space : O(1) extra, apart from the answer


def p1():
    # Problem 1 : POTD Leetcode 1992. Find All Groups of Farmland - https://leetcode.com/problems/find-all-groups-of-farmland/description/?envType=daily-question&envId=2026-12-15

    testcase = [
        [[[1, 0, 0], [0, 1, 1], [0, 1, 1]], [[0, 0, 0, 0], [1, 1, 2, 2]]],
        [[[1, 1], [1, 1]], [[0, 0, 1, 1]]],
        [[[0]], []],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.findFarmland(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def nodeLevel(self, adj: list[list[int]], X: int) -> int:
        V = len(adj)

        # level = fewest edges from vertex 0, found with a breadth first search
        level = [-1] * V
        level[0] = 0
        queue = deque([0])

        while queue:
            node = queue.popleft()

            for neighbor in adj[node]:
                if level[neighbor] == -1:
                    level[neighbor] = level[node] + 1
                    queue.append(neighbor)

        return level[X]

        # Complexity analysis
        # Time : O(V + E)
        # Space : O(V)


def p2():
    # Problem 2 : POTD Geeksforgeeks Level of Node - https://www.geeksforgeeks.org/problems/level-of-nodes-1587115620/1

    testcase = [
        [5, [[1, 2], [0, 3], [0, 4], [1], [2]], 4, 2],
        [5, [[1, 2], [0, 3], [0, 4], [1], [2]], 0, 0],
        [4, [[1], [0], [3], [2]], 3, -1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.nodeLevel(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        # keep the interval that ends earliest each time : it leaves the most room for the rest
        intervals = sorted(intervals, key=lambda interval: interval[1])

        removed = 0
        last_end = intervals[0][1]

        for start, end in intervals[1:]:
            if start < last_end:
                # overlaps the interval we kept, so remove this one
                removed += 1
            else:
                last_end = end

        return removed

        # Complexity analysis
        # Time : O(N log N)
        # Space : O(N)


def p3():
    # Problem 3 : NC150 Leetcode 435. Non-overlapping Intervals - https://leetcode.com/problems/non-overlapping-intervals/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[[1, 2], [2, 3], [3, 4], [1, 3]], 1],
        [[[1, 2], [1, 2], [1, 2]], 2],
        [[[1, 2], [2, 3]], 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.eraseOverlapIntervals(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 15 of December 2026

    p1()

    p2()

    p3()
