class Solution1:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        N = len(s1)
        M = len(s2)

        # seen = states (i, j, diff) already tried that did not work
        # diff = (length written by s1 so far) - (length written by s2 so far)
        seen = set()

        def check(i: int, j: int, diff: int) -> bool:
            if i == N and j == M:
                return diff == 0

            if (i, j, diff) in seen:
                return False

            # a number in s1 : try 1, 2 or 3 digits as its value
            if i < N and s1[i].isdigit():
                value = 0
                for k in range(i, min(i + 3, N)):
                    if not s1[k].isdigit():
                        break
                    value = value * 10 + int(s1[k])
                    if check(k + 1, j, diff + value):
                        return True

            # a number in s2 : same idea
            elif j < M and s2[j].isdigit():
                value = 0
                for k in range(j, min(j + 3, M)):
                    if not s2[k].isdigit():
                        break
                    value = value * 10 + int(s2[k])
                    if check(i, k + 1, diff - value):
                        return True

            # both sides now point at a letter (or ended)
            elif diff == 0:
                if i < N and j < M and s1[i] == s2[j]:
                    if check(i + 1, j + 1, 0):
                        return True

            elif diff > 0:
                # s1 is ahead, so a letter of s2 fills one of its extra characters
                if j < M and check(i, j + 1, diff - 1):
                    return True

            else:
                # s2 is ahead, so a letter of s1 fills one of its extra characters
                if i < N and check(i + 1, j, diff + 1):
                    return True

            seen.add((i, j, diff))
            return False

        return check(0, 0, 0)

        # Complexity analysis
        # Time : O(N * M * D) where D = range of diff (about 2 * 999), each state tries at most 3 moves
        # Space : O(N * M * D)


def p1():
    # Problem 1 : POTD Leetcode 2060. Check if an Original String Exists Given Two Encoded Strings - https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/description/?envType=daily-question&envId=2026-12-21

    testcase = [
        ["internationalization", "i18n", True],
        ["l123e", "44", True],
        ["a5b", "c5b", False],
        ["ab", "a2", False],
        ["a5b", "a5b", True],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.possiblyEquals(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def decodeArray(self, presum: list[int]) -> list[int]:
        arr = []

        for i in range(len(presum)):
            if i == 0:
                arr.append(presum[0])
            else:
                # prefix[i] - prefix[i - 1] is exactly the element at i
                arr.append(presum[i] - presum[i - 1])

        return arr

        # Complexity analysis
        # Time : O(N)
        # Space : O(N) for the answer


def p2():
    # Problem 2 : POTD Geeksforgeeks Original Array from Prefix Sums - https://www.geeksforgeeks.org/problems/original-array-from-prefix-sums/1

    testcase = [
        [[5, 7, 10], [5, 2, 3]],
        [[1, 3, 6, 10], [1, 2, 3, 4]],
        [[4], [4]],
        [[2, 0, -3], [2, -2, -3]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.decodeArray(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


if __name__ == "__main__":
    # Day 21 of December 2026

    p1()

    p2()
