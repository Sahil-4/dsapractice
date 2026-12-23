class Solution1:
    def appealSum(self, s: str) -> int:
        # last[ch] = index of the previous occurrence of ch, -1 if none
        last = {}
        total = 0

        # current = total appeal of all substrings ending at the current index
        current = 0

        for i in range(len(s)):
            ch = s[i]
            prev = last.get(ch, -1)

            # ch adds 1 to every substring that starts after its previous occurrence
            current += i - prev
            total += current

            last[ch] = i

        return total

        # Complexity analysis
        # Time : O(N)
        # Space : O(1) as there are at most 26 letters


def p1():
    # Problem 1 : POTD Leetcode 2262. Total Appeal of A String - https://leetcode.com/problems/total-appeal-of-a-string/description/?envType=daily-question&envId=2026-12-23

    testcase = [
        ["abbca", 28],
        ["code", 20],
        ["aaa", 6],
        ["z", 1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.appealSum(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        # elements placed at the front, in the order they were placed (last one is the current front)
        frontPart = [arr[0]]
        # elements placed at the back, in the order they were placed
        backPart = []

        for i in range(1, len(arr)):
            # a bigger or equal value at the front keeps the result as large as possible
            if arr[i] >= frontPart[-1]:
                frontPart.append(arr[i])
            else:
                backPart.append(arr[i])

        # the last element placed at the front is the first element of the result
        return frontPart[::-1] + backPart

        # Complexity analysis
        # Time : O(N)
        # Space : O(N)


def p2():
    # Problem 2 : POTD Geeksforgeeks Largest Permutation with Corner Insertions - https://www.geeksforgeeks.org/problems/lexicographically-largest-permutation/1

    testcase = [
        [[3, 1, 2, 4], [4, 3, 1, 2]],
        [[2, 5, 1, 7, 3], [7, 5, 2, 1, 3]],
        [[1, 2, 3, 4], [4, 3, 2, 1]],
        [[2, 2, 1, 2], [2, 2, 2, 1]],
        [[5], [5]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.largestPermutation(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


if __name__ == "__main__":
    # Day 23 of December 2026

    p1()

    p2()
