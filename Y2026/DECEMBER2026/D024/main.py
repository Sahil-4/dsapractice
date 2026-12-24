class Solution1:
    def bulbSwitch(self, n: int) -> int:
        # bulb i is toggled once for every divisor of i, so it ends on only if i has an odd
        # number of divisors, which happens exactly when i is a perfect square
        # so the answer is how many perfect squares are in 1..n
        count = 0

        while (count + 1) * (count + 1) <= n:
            count += 1

        return count

        # Complexity analysis
        # Time : O(sqrt(N))
        # Space : O(1)


def p1():
    # Problem 1 : POTD Leetcode 319. Bulb Switcher - https://leetcode.com/problems/bulb-switcher/description/?envType=daily-question&envId=2026-12-24

    testcase = [
        [3, 1],
        [0, 0],
        [1, 1],
        [9, 3],
        [1000000000, 31622],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.bulbSwitch(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def longestEqualK(self, arr: list[int], k: int) -> int:
        N = len(arr)

        # indexes of the window, kept so that their values go from big to small
        # the first index (at head) always holds the maximum of the window
        maxIndexes = []
        head = 0

        # sum of the current window
        windowSum = 0
        left = 0
        best = 0

        for right in range(N):
            windowSum += arr[right]

            # drop smaller values from the back, they can never be the maximum again
            while len(maxIndexes) > head and arr[maxIndexes[-1]] <= arr[right]:
                maxIndexes.pop()
            maxIndexes.append(right)

            # increments needed = (maximum * length) - sum, shrink while it is too many
            while arr[maxIndexes[head]] * (right - left + 1) - windowSum > k:
                windowSum -= arr[left]

                if maxIndexes[head] == left:
                    head += 1

                left += 1

            best = max(best, right - left + 1)

        return best

        # Complexity analysis
        # Time : O(N) as each index is added and removed at most once
        # Space : O(N)


def p2():
    # Problem 2 : POTD Geeksforgeeks Longest Equal Subarray with K Increments - https://www.geeksforgeeks.org/problems/longest-equal-subarray-with-at-most-k-increments/1

    testcase = [
        [[2, 4, 8, 5, 9, 6], 6, 3],
        [[1, 2, 2, 3, 3, 3, 4], 2, 5],
        [[1, 1, 1], 7, 3],
        [[5, 1], 0, 1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.longestEqualK(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


if __name__ == "__main__":
    # Day 24 of December 2026

    p1()

    p2()
