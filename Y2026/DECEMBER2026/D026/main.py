class Solution1:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        # state[i] is True when the i-th light bulb is on, bulbs are numbered from 1
        state = [False] * 101

        for bulb in bulbs:
            state[bulb] = not state[bulb]

        result = []

        for i in range(1, 101):
            if state[i]:
                result.append(i)

        return result

        # Complexity analysis
        # Time : O(N + 100)
        # Space : O(100)


def p1():
    # Problem 1 : POTD Leetcode 3842. Toggle Light Bulbs - https://leetcode.com/problems/toggle-light-bulbs/?envType=daily-question&envId=2026-12-26

    testcase = [
        [[10, 30, 20, 10], [20, 30]],
        [[100, 100], []],
        [[5], [5]],
        [[3, 1, 2, 3, 2, 3], [1, 3]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.toggleLightBulbs(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def minDeques(self, arr: list[int]) -> int:
        N = len(arr)

        # each deque ends up as a block of the sorted array, and its elements must arrive so that
        # the ones already inserted always touch each other in sorted order
        # so write down for every sorted value the position where it appears in arr
        indexOf = {}

        for i in range(N):
            indexOf[arr[i]] = i

        positions = []

        for value in sorted(arr):
            positions.append(indexOf[value])

        # a block is fine when its positions go down and then go up (the smallest position is
        # the first element inserted, and the deque grows to both sides from it)
        # so cut the sorted order into the fewest blocks that go down and then up
        count = 1
        rising = False

        for i in range(1, N):
            if positions[i] < positions[i - 1]:
                if rising:
                    # going down again after going up, this block cannot continue
                    count += 1
                    rising = False
            else:
                rising = True

        return count

        # Complexity analysis
        # Time : O(N log N) for the sort
        # Space : O(N)


def p2():
    # Problem 2 : POTD Geeksforgeeks Minimum Deques to Sort Array - https://www.geeksforgeeks.org/problems/minimum-deques-to-sort-an-array/1

    testcase = [
        [[50, 45, 55, 60, 65, 40, 70, 35, 30, 75], 1],
        [[3, 6, 0, 9, 5, 4], 2],
        [[7], 1],
        [[1, 2, 3, 4], 1],
        [[2, 4, 1, 3], 2],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.minDeques(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


if __name__ == "__main__":
    # Day 26 of December 2026

    p1()

    p2()
