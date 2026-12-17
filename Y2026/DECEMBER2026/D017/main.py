class Solution1:
    def longestArithmetic(self, nums: list[int]) -> int:
        N = len(nums)

        if N <= 2:
            return N

        # left[i] : length of the arithmetic run (constant difference) that ends at i
        left = [1] * N
        left[1] = 2
        for i in range(2, N):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        # right[i] : length of the arithmetic run that starts at i
        right = [1] * N
        right[N - 2] = 2
        for i in range(N - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        # no replacement needed
        longest = max(left)

        # replace nums[i] with any integer
        for i in range(N):
            # it can always extend the run that ends just before it
            if i > 0:
                longest = max(longest, left[i - 1] + 1)

            # it can always extend the run that starts just after it
            if i < N - 1:
                longest = max(longest, right[i + 1] + 1)

            # it can join both sides if its two neighbors fit one common difference
            if 0 < i < N - 1:
                gap = nums[i + 1] - nums[i - 1]

                if gap % 2 == 0:
                    diff = gap // 2

                    left_length = 1
                    if i >= 2 and nums[i - 1] - nums[i - 2] == diff:
                        left_length = left[i - 1]

                    right_length = 1
                    if i + 2 < N and nums[i + 2] - nums[i + 1] == diff:
                        right_length = right[i + 1]

                    longest = max(longest, left_length + 1 + right_length)

        return longest

        # Complexity analysis
        # Time : O(N)
        # Space : O(N)


def p1():
    # Problem 1 : POTD Leetcode 3872. Longest Arithmetic Sequence After Changing At Most One Element - https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/description/?envType=daily-question&envId=2026-12-17

    testcase = [
        [[9, 7, 5, 10, 1], 5],
        [[1, 2, 6, 7], 3],
        [[1, 3, 5, 7], 4],
        [[1, 2, 4, 8, 16], 3],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.longestArithmetic(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def isTree(self, V: int, edges: list[list[int]]) -> bool:
        # a tree has exactly V - 1 edges and is connected
        if len(edges) != V - 1:
            return False

        adj = [[] for _ in range(V)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        seen = [False] * V
        seen[0] = True
        stack = [0]
        reached = 1

        while stack:
            node = stack.pop()

            for neighbor in adj[node]:
                if not seen[neighbor]:
                    seen[neighbor] = True
                    reached += 1
                    stack.append(neighbor)

        return reached == V

        # Complexity analysis
        # Time : O(V + E)
        # Space : O(V + E)


def p2():
    # Problem 2 : POTD Geeksforgeeks Graph is Tree or Not - https://www.geeksforgeeks.org/problems/is-it-a-tree/1

    testcase = [
        [4, [[0, 1], [1, 2], [2, 3]], True],
        [3, [[0, 1], [1, 2], [2, 0]], False],
        [4, [[0, 1], [2, 3]], False],
        [4, [[0, 1], [1, 2], [0, 2]], False],
        [1, [], True],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.isTree(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def mergeTriplets(self, triplets: list[list[int]], target: list[int]) -> bool:
        found = [False, False, False]

        for triplet in triplets:
            # merging takes the maximum, so a triplet with any value above the target is unusable
            if (
                triplet[0] > target[0]
                or triplet[1] > target[1]
                or triplet[2] > target[2]
            ):
                continue

            for i in range(3):
                if triplet[i] == target[i]:
                    found[i] = True

        return all(found)

        # Complexity analysis
        # Time : O(N)
        # Space : O(1)


def p3():
    # Problem 3 : NC150 Leetcode 1899. Merge Triplets to Form Target Triplet - https://leetcode.com/problems/merge-triplets-to-form-target-triplet/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[[2, 5, 3], [1, 8, 4], [1, 7, 5]], [2, 7, 5], True],
        [[[3, 4, 5], [4, 5, 6]], [3, 2, 5], False],
        [[[2, 5, 3], [2, 3, 4], [1, 2, 5], [5, 2, 3]], [5, 5, 5], True],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.mergeTriplets(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 17 of December 2026

    p1()

    p2()

    p3()
