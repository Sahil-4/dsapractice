from collections import deque


class Solution1:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        # disjoint set union : every set is a group of people connected through friendships
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]

            return x

        result = []

        for u, v in requests:
            root_u, root_v = find(u), find(v)

            # already in the same group, the friendship changes nothing
            if root_u == root_v:
                result.append(True)
                continue

            # merging the two groups is allowed only if no restricted pair
            # would end up with one person in each group
            allowed = True
            for x, y in restrictions:
                root_x, root_y = find(x), find(y)

                if (root_x == root_u and root_y == root_v) or (
                    root_x == root_v and root_y == root_u
                ):
                    allowed = False
                    break

            if allowed:
                parent[root_u] = root_v

            result.append(allowed)

        return result

        # Complexity analysis
        # Time : O(Q * R * alpha(N)), Q = len(requests), R = len(restrictions)
        # Space : O(N)


def p1():
    # Problem 1 : POTD Leetcode 2076. Process Restricted Friend Requests - https://leetcode.com/problems/process-restricted-friend-requests/description/?envType=daily-question&envId=2026-11-29

    testcase = [
        [3, [[0, 1]], [[0, 2], [2, 1]], [True, False]],
        [3, [[0, 1]], [[1, 2], [0, 2]], [True, False]],
        [
            5,
            [[0, 1], [1, 2], [2, 3]],
            [[0, 4], [1, 2], [3, 1], [3, 4]],
            [True, False, True, False],
        ],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.friendRequests(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        # breadth first search : the first time v is reached is along a path with the fewest edges
        distance = [-1] * len(adj)
        distance[u] = 0
        queue = deque([u])

        while queue:
            node = queue.popleft()

            if node == v:
                return distance[node]

            for neighbor in adj[node]:
                if distance[neighbor] == -1:
                    distance[neighbor] = distance[node] + 1
                    queue.append(neighbor)

        return -1

        # Complexity analysis
        # Time : O(V + E)
        # Space : O(V)


def p2():
    # Problem 2 : POTD Geeksforgeeks Minimum Edges Between Two Vertices - https://www.geeksforgeeks.org/problems/minimum-number-of-edges-between-two-vertices/1

    testcase = [
        [[[1, 2], [0, 3], [0, 3], [1, 2]], 0, 3, 2],
        [[[1], [0], [3], [2]], 0, 3, -1],
        [[[1], [0, 2], [1]], 2, 2, 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.minEdges(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def search(self, nums: list[int], target: int) -> int:
        low, high = 0, len(nums) - 1

        while low <= high:
            mid = low + (high - low) // 2

            if nums[mid] == target:
                return mid

            if nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1

        return -1

        # Complexity analysis
        # Time : O(Log(N))
        # Space : O(1)


def p3():
    # Problem 3 : NC150 Leetcode 704. Binary Search - https://leetcode.com/problems/binary-search/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[-1, 0, 3, 5, 9, 12], 9, 4],
        [[-1, 0, 3, 5, 9, 12], 2, -1],
        [[5], 5, 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.search(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 29 of November 2026

    p1()

    p2()

    p3()
