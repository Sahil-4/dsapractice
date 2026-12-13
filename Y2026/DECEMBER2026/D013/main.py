class Solution1:
    def replaceDigits(self, s: str) -> str:
        result = list(s)

        # every digit at an odd index shifts the letter just before it
        for i in range(1, len(s), 2):
            result[i] = chr(ord(s[i - 1]) + int(s[i]))

        return "".join(result)

        # Complexity analysis
        # Time : O(N)
        # Space : O(N)


def p1():
    # Problem 1 : POTD Leetcode 1844. Replace All Digits with Characters - https://leetcode.com/problems/replace-all-digits-with-characters/description/?envType=daily-question&envId=2026-12-13

    testcase = [
        ["a1c1e1", "abcdef"],
        ["a1b2c3d4e", "abbdcfdhe"],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.replaceDigits(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def longestCycle(self, adj: list[list[int]]) -> int:
        V = len(adj)

        # every vertex has at most one outgoing edge, so just follow it
        longest = -1
        visited = [False] * V

        for start in range(V):
            if visited[start]:
                continue

            # step at which each vertex was reached in this walk
            step_of = {}
            node = start
            step = 0

            while node != -1 and not visited[node]:
                visited[node] = True
                step_of[node] = step
                step += 1
                node = adj[node][0] if adj[node] else -1

            # the walk ended on a vertex of this same walk : that is a new cycle
            if node in step_of:
                longest = max(longest, step - step_of[node])

        return longest

        # Complexity analysis
        # Time : O(V)
        # Space : O(V)


def p2():
    # Problem 2 : POTD Geeksforgeeks Longest Cycle in Special Graph - https://www.geeksforgeeks.org/problems/length-of-longest-cycle-in-a-graph/1

    testcase = [
        [[[1], [2], [3], [1]], 3],
        [[[1], [2], []], -1],
        [[[1], [0], [3], [4], [2]], 3],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.longestCycle(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)

        if total % 2 == 1:
            return False

        target = total // 2

        # every sum that some subset of the numbers seen so far can make
        sums = {0}

        for num in nums:
            sums = sums | {s + num for s in sums if s + num <= target}

        return target in sums

        # Complexity analysis
        # Time : O(N * S) where S = sum(nums) / 2
        # Space : O(S)


def p3():
    # Problem 3 : NC150 Leetcode 416. Partition Equal Subset Sum - https://leetcode.com/problems/partition-equal-subset-sum/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[1, 5, 11, 5], True],
        [[1, 2, 3, 5], False],
        [[2, 2], True],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.canPartition(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


class Solution4:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        ROWS = len(heights)
        COLS = len(heights[0])

        # walk uphill from the ocean edge : every cell reached can flow down to that ocean
        def reach(starts: list[tuple[int, int]]) -> set[tuple[int, int]]:
            seen = set(starts)
            stack = list(starts)

            while stack:
                r, c = stack.pop()

                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in seen:
                        if heights[nr][nc] >= heights[r][c]:
                            seen.add((nr, nc))
                            stack.append((nr, nc))

            return seen

        pacific = [(0, c) for c in range(COLS)] + [(r, 0) for r in range(ROWS)]
        atlantic = [(ROWS - 1, c) for c in range(COLS)] + [
            (r, COLS - 1) for r in range(ROWS)
        ]

        both = reach(pacific) & reach(atlantic)

        return sorted([r, c] for r, c in both)

        # Complexity analysis
        # Time : O(R * C)
        # Space : O(R * C)


def p4():
    # Problem 4 : NC150 Leetcode 417. Pacific Atlantic Water Flow - https://leetcode.com/problems/pacific-atlantic-water-flow/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [
            [
                [1, 2, 2, 3, 5],
                [3, 2, 3, 4, 4],
                [2, 4, 5, 3, 1],
                [6, 7, 1, 4, 5],
                [5, 1, 1, 2, 4],
            ],
            [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]],
        ],
        [[[1]], [[0, 0]]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s4 = Solution4()
        result = s4.pacificAtlantic(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P4): result={result}")


if __name__ == "__main__":
    # Day 13 of December 2026

    p1()

    p2()

    p3()

    p4()
