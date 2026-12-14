class Solution1:
    def countPyramids(self, grid: list[list[int]]) -> int:
        # a pyramid with its apex at the top : count them, then flip the grid upside down
        # so the inverse pyramids become ordinary pyramids and count those the same way
        return self.countDownPyramids(grid) + self.countDownPyramids(grid[::-1])

    def countDownPyramids(self, grid: list[list[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])

        # height[r][c] : tallest pyramid with its apex at (r, c), going down, 0 if the cell is barren
        height = [[0] * COLS for _ in range(ROWS)]
        total = 0

        for r in range(ROWS - 1, -1, -1):
            for c in range(COLS):
                if grid[r][c] == 0:
                    continue

                if r == ROWS - 1 or c == 0 or c == COLS - 1:
                    height[r][c] = 1
                else:
                    # the three cells right below must all hold a pyramid, the smallest decides
                    below = min(
                        height[r + 1][c - 1], height[r + 1][c], height[r + 1][c + 1]
                    )
                    height[r][c] = below + 1

                # heights 2 .. height give one pyramid each (height 1 is a single cell)
                total += height[r][c] - 1

        return total

        # Complexity analysis
        # Time : O(R * C)
        # Space : O(R * C)


def p1():
    # Problem 1 : POTD Leetcode 2088. Count Fertile Pyramids in a Land - https://leetcode.com/problems/count-fertile-pyramids-in-a-land/description/?envType=daily-question&envId=2026-12-14

    testcase = [
        [[[0, 1, 1, 0], [1, 1, 1, 1]], 2],
        [[[1, 1, 1], [1, 1, 1]], 2],
        [[[1, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 0, 0, 1]], 13],
        [[[1, 0, 1], [0, 0, 0], [1, 0, 1]], 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.countPyramids(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        forward = [[] for _ in range(n)]
        backward = [[] for _ in range(n)]

        # rooms are numbered from 1, the lists are indexed from 0
        for u, v in gates:
            forward[u - 1].append(v - 1)
            backward[v - 1].append(u - 1)

        # mark every room reached from a start room by following the given edges
        def reach(start: int, edges: list[list[int]], seen: list[bool]) -> None:
            seen[start] = True
            stack = [start]

            while stack:
                node = stack.pop()

                for neighbor in edges[node]:
                    if not seen[neighbor]:
                        seen[neighbor] = True
                        stack.append(neighbor)

        # a room that every room can reach is a "mother vertex" of the reversed graph :
        # the start of the last search that had to be restarted is the only possible one
        seen = [False] * n
        candidate = 0

        for start in range(n):
            if not seen[start]:
                candidate = start
                reach(start, backward, seen)

        # check that every room really can reach the candidate
        reaches_candidate = [False] * n
        reach(candidate, backward, reaches_candidate)

        if not all(reaches_candidate):
            return 0

        # the rooms everyone can reach are exactly the rooms in the candidate's own cycle group :
        # they reach the candidate and the candidate reaches them
        reached_by_candidate = [False] * n
        reach(candidate, forward, reached_by_candidate)

        return sum(reached_by_candidate)

        # Complexity analysis
        # Time : O(N + M)
        # Space : O(N + M)


def p2():
    # Problem 2 : POTD Geeksforgeeks Reachable Rooms - https://www.geeksforgeeks.org/problems/kill-captain-america0228/1

    testcase = [
        [5, [[1, 2], [2, 3], [3, 4], [4, 3], [5, 4]], 2],
        [2, [[1, 2]], 1],
        [3, [[1, 2], [1, 3]], 0],
        [3, [[1, 2], [2, 3], [3, 1]], 3],
        [1, [], 1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.reachableRooms(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        longest = 0

        for right in range(len(s)):
            count[s[right]] = count.get(s[right], 0) + 1

            # window length minus its most common letter = letters that must be replaced
            while (right - left + 1) - max(count.values()) > k:
                count[s[left]] -= 1
                left += 1

            longest = max(longest, right - left + 1)

        return longest

        # Complexity analysis
        # Time : O(26 * N)
        # Space : O(26)


def p3():
    # Problem 3 : NC150 Leetcode 424. Longest Repeating Character Replacement - https://leetcode.com/problems/longest-repeating-character-replacement/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        ["ABAB", 2, 4],
        ["AABABBA", 1, 4],
        ["A", 0, 1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.characterReplacement(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 14 of December 2026

    p1()

    p2()

    p3()
