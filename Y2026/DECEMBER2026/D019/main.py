class Solution1:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        built = ""

        # join the words one at a time : s must match exactly after some word
        for word in words:
            built += word

            if built == s:
                return True

            # as long as s (or longer) without matching, and later words only make it longer
            if len(built) >= len(s):
                return False

        return False

        # Complexity analysis
        # Time : O(N) where N = len(s), as joining stops once the text reaches that length
        # Space : O(N)


def p1():
    # Problem 1 : POTD Leetcode 1961. Check If String Is a Prefix of Array - https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/description/?envType=daily-question&envId=2026-12-19

    testcase = [
        ["iloveleetcode", ["i", "love", "leetcode", "apples"], True],
        ["iloveleetcode", ["apples", "i", "love", "leetcode"], False],
        ["ile", ["i", "love", "leetcode"], False],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.isPrefixString(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def getMinDiff(self, arr: list[int], k: int) -> int:
        arr = sorted(arr)
        N = len(arr)

        # every tower goes up by k
        best = arr[-1] - arr[0]

        # the first i towers go up by k and the rest go down by k
        for i in range(1, N):
            # a tower cannot end up with a negative height
            if arr[i] - k < 0:
                continue

            smallest = min(arr[0] + k, arr[i] - k)
            largest = max(arr[i - 1] + k, arr[-1] - k)

            best = min(best, largest - smallest)

        return best

        # Complexity analysis
        # Time : O(N log N)
        # Space : O(N)


def p2():
    # Problem 2 : POTD Geeksforgeeks Minimize the Heights - https://www.geeksforgeeks.org/problems/minimize-the-heights3351/1

    testcase = [
        [[1, 5, 8, 10], 2, 5],
        [[3, 9, 12, 16, 20], 3, 11],
        [[1, 15, 10], 6, 5],
        [[4], 2, 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.getMinDiff(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        # squared distance is enough to compare, no square root needed
        ordered = sorted(points, key=lambda point: point[0] ** 2 + point[1] ** 2)

        return ordered[:k]

        # Complexity analysis
        # Time : O(N log N)
        # Space : O(N)


def p3():
    # Problem 3 : NC150 Leetcode 973. K Closest Points to Origin - https://leetcode.com/problems/k-closest-points-to-origin/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[[1, 3], [-2, 2]], 1, [[-2, 2]]],
        [[[3, 3], [5, -1], [-2, 4]], 2, [[3, 3], [-2, 4]]],
        [[[0, 1], [1, 0]], 2, [[0, 1], [1, 0]]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.kClosest(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 19 of December 2026

    p1()

    p2()

    p3()
