from collections import deque
from math import gcd


class Solution1:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x: int, y: int) -> int:
            return x // gcd(x, y) * y

        ab, bc, ac = lcm(a, b), lcm(b, c), lcm(a, c)
        abc = lcm(ab, c)

        def count(x: int) -> int:
            # numbers in [1, x] divisible by a, b or c : inclusion exclusion
            return x // a + x // b + x // c - x // ab - x // bc - x // ac + x // abc

        # count is non decreasing in x, binary search the smallest x with count(x) >= n.
        # n * min(a, b, c) is always enough : it already has n multiples of the smallest number
        low, high = 1, n * min(a, b, c)

        while low < high:
            mid = (low + high) // 2

            if count(mid) >= n:
                high = mid
            else:
                low = mid + 1

        return low

        # Complexity analysis
        # Time : O(Log(n * min(a, b, c)))
        # Space : O(1)


def p1():
    # Problem 1 : POTD Leetcode 1201. Ugly Number III - https://leetcode.com/problems/ugly-number-iii/description/?envType=daily-question&envId=2026-12-01

    testcase = [
        [3, 2, 3, 5, 4],
        [4, 2, 3, 4, 6],
        [5, 2, 11, 13, 10],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.nthUglyNumber(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def isCycle(self, adj: list[list[int]]) -> bool:
        V = len(adj)
        visited = [False] * V

        # the graph may be disconnected : start a search from every unvisited vertex
        for start in range(V):
            if visited[start]:
                continue

            visited[start] = True
            queue = deque([(start, -1)])

            while queue:
                node, parent = queue.popleft()

                for neighbor in adj[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        queue.append((neighbor, node))
                    elif neighbor != parent:
                        # reached a visited vertex that is not the one we came from
                        return True

        return False

        # Complexity analysis
        # Time : O(V + E)
        # Space : O(V)


def p2():
    # Problem 2 : POTD Geeksforgeeks Undirected Graph Cycle - https://www.geeksforgeeks.org/problems/detect-cycle-in-an-undirected-graph/1

    testcase = [
        [[[1, 2], [0, 2], [0, 1, 3], [2]], True],
        [[[1], [0, 2], [1, 3], [2]], False],
        [[[1], [0], [3], [2]], False],
        [[[1], [0], [3, 4], [2, 4], [2, 3]], True],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.isCycle(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def findDuplicate(self, nums: list[int]) -> int:
        # treat i -> nums[i] as a linked list : the duplicate value is where two indices
        # point to the same node, so the list has a cycle starting at the duplicate
        slow = fast = nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        # the cycle entrance is found by restarting one pointer from the head
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow

        # Complexity analysis
        # Time : O(N)
        # Space : O(1)


def p3():
    # Problem 3 : NC150 Leetcode 287. Find the Duplicate Number - https://leetcode.com/problems/find-the-duplicate-number/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[1, 3, 4, 2, 2], 2],
        [[3, 1, 3, 4, 2], 3],
        [[3, 3, 3, 3, 3], 3],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.findDuplicate(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


class Solution4:
    def findCheapestPrice(
        self, n: int, flights: list[list[int]], src: int, dst: int, k: int
    ) -> int:
        INF = float("inf")

        # Bellman Ford limited to k + 1 edges : round i holds the cheapest price using at most i flights
        price = [INF] * n
        price[src] = 0

        for _ in range(k + 1):
            # read from the previous round only, so a round never uses more than one extra flight
            previous = price[:]

            for u, v, cost in flights:
                if previous[u] != INF and previous[u] + cost < price[v]:
                    price[v] = previous[u] + cost

        return int(price[dst]) if price[dst] != INF else -1

        # Complexity analysis
        # Time : O(K * E)
        # Space : O(N)


def p4():
    # Problem 4 : NC150 Leetcode 787. Cheapest Flights Within K Stops - https://leetcode.com/problems/cheapest-flights-within-k-stops/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [
            4,
            [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]],
            0,
            3,
            1,
            700,
        ],
        [3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1, 200],
        [3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0, 500],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s4 = Solution4()
        result = s4.findCheapestPrice(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P4): result={result}")


if __name__ == "__main__":
    # Day 1 of December 2026

    p1()

    p2()

    p3()

    p4()
