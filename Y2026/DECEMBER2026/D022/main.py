class Solution1:
    def minDeletion(self, s: str, k: int) -> int:
        count = {}

        for ch in s:
            if ch in count:
                count[ch] += 1
            else:
                count[ch] = 1

        # smallest frequencies first, those characters are the cheapest to remove completely
        frequencies = sorted(count.values())

        removeCount = len(frequencies) - k
        deletions = 0

        for i in range(removeCount):
            deletions += frequencies[i]

        return deletions

        # Complexity analysis
        # Time : O(N + D log D) where D = number of distinct characters (at most 26)
        # Space : O(D)


def p1():
    # Problem 1 : POTD Leetcode 3545. Minimum Deletions for At Most K Distinct Characters - https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/description/?envType=daily-question&envId=2026-12-22

    testcase = [
        ["abc", 2, 1],
        ["aabb", 2, 0],
        ["yyyzz", 1, 2],
        ["aaabbbcccddde", 2, 7],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.minDeletion(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def pointCounts(self, n: int, intervals: list[list[int]]) -> list[int]:
        # diff[i] holds the change in count when moving from point i - 1 to point i
        diff = [0] * (n + 1)

        for l, r, count in intervals:
            diff[l] += count
            diff[r + 1] -= count

        result = []
        running = 0

        for i in range(n):
            running += diff[i]
            result.append(running)

        return result

        # Complexity analysis
        # Time : O(N + Q) where Q = len(intervals)
        # Space : O(N)


def p2():
    # Problem 2 : POTD Geeksforgeeks Total Point Counts from Intervals - https://www.geeksforgeeks.org/problems/total-point-counts-from-intervals/1

    testcase = [
        [5, [[0, 1, 9], [1, 3, 5], [2, 4, 7]], [9, 14, 12, 12, 7]],
        [3, [[0, 2, 4]], [4, 4, 4]],
        [4, [[3, 3, 2], [0, 0, 1]], [1, 0, 0, 2]],
        [1, [], [0]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.pointCounts(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


if __name__ == "__main__":
    # Day 22 of December 2026

    p1()

    p2()
