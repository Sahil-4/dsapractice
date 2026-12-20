class Solution1:
    def subArrayRanges(self, nums: list[int]) -> int:
        N = len(nums)
        total = 0

        # fix the start, then grow the subarray while tracking its min and max
        for start in range(N):
            smallest = nums[start]
            largest = nums[start]

            for end in range(start, N):
                smallest = min(smallest, nums[end])
                largest = max(largest, nums[end])
                total += largest - smallest

        return total

        # Complexity analysis
        # Time : O(N^2)
        # Space : O(1)


def p1():
    # Problem 1 : POTD Leetcode 2104. Sum of Subarray Ranges - https://leetcode.com/problems/sum-of-subarray-ranges/description/?envType=daily-question&envId=2026-12-20

    testcase = [
        [[1, 2, 3], 4],
        [[1, 3, 3], 4],
        [[4, -2, -3, 4, 1], 59],
        [[5], 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.subArrayRanges(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def longCommSubstr(self, s1: str, s2: str) -> int:
        N = len(s1)
        M = len(s2)

        # prev[j] = length of the common substring ending at s1[i-1] and s2[j-1]
        prev = [0] * (M + 1)
        best = 0

        for i in range(1, N + 1):
            curr = [0] * (M + 1)

            for j in range(1, M + 1):
                if s1[i - 1] == s2[j - 1]:
                    curr[j] = prev[j - 1] + 1
                    best = max(best, curr[j])

            prev = curr

        return best

        # Complexity analysis
        # Time : O(N * M)
        # Space : O(M)


def p2():
    # Problem 2 : POTD Geeksforgeeks Longest Common Substring - https://www.geeksforgeeks.org/problems/longest-common-substring1452/1

    testcase = [
        ["ABCDGH", "ACDGHR", 4],
        ["abc", "acb", 1],
        ["abc", "xyz", 0],
        ["Abc", "abc", 2],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.longCommSubstr(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class TimeMap:
    def __init__(self):
        # key -> list of [timestamp, value], timestamps are added in increasing order
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []

        self.store[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""

        pairs = self.store[key]
        left = 0
        right = len(pairs) - 1
        answer = ""

        # binary search for the latest timestamp that is <= the asked timestamp
        while left <= right:
            mid = (left + right) // 2

            if pairs[mid][0] <= timestamp:
                answer = pairs[mid][1]
                left = mid + 1
            else:
                right = mid - 1

        return answer

        # Complexity analysis
        # Time : set O(1), get O(log N) where N = number of values stored for that key
        # Space : O(total number of set calls)


def p3():
    # Problem 3 : NC150 Leetcode 981. Time Based Key-Value Store - https://leetcode.com/problems/time-based-key-value-store/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [
            ["TimeMap", "set", "get", "get", "set", "get", "get"],
            [
                [],
                ["foo", "bar", 1],
                ["foo", 1],
                ["foo", 3],
                ["foo", "bar2", 4],
                ["foo", 4],
                ["foo", 5],
            ],
            [None, None, "bar", "bar", None, "bar2", "bar2"],
        ],
        [
            ["TimeMap", "get", "set", "get", "get"],
            [
                [],
                ["a", 5],
                ["a", "x", 10],
                ["a", 9],
                ["a", 10],
            ],
            [None, "", None, "", "x"],
        ],
    ]

    for line in testcase:
        [operations, arguments, expected] = line
        obj = None
        result = []

        for operation, argument in zip(operations, arguments):
            if operation == "TimeMap":
                obj = TimeMap(*argument)
                result.append(None)
            else:
                result.append(getattr(obj, operation)(*argument))

        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 20 of December 2026

    p1()

    p2()

    p3()
