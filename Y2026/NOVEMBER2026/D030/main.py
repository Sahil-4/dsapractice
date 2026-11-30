import heapq
from collections import deque


class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.counter = 0
        self.discount = discount

        self.product_price = dict()
        for product_id, price in zip(products, prices):
            self.product_price[product_id] = price

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.counter = (self.counter + 1) % self.n

        discount = 0 if self.counter != 0 else self.discount
        bill = 0
        for product_id, quantity in zip(product, amount):
            bill += self.product_price[product_id] * quantity

        return bill * ((100 - discount) / 100)


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)


def p1():
    # Problem 1 : POTD Leetcode 1357. Apply Discount Every n Orders - https://leetcode.com/problems/apply-discount-every-n-orders/description/?envType=daily-question&envId=2026-11-30

    testcase = [
        [
            [
                "Cashier",
                "getBill",
                "getBill",
                "getBill",
                "getBill",
                "getBill",
                "getBill",
                "getBill",
            ],
            [
                [3, 50, [1, 2, 3, 4, 5, 6, 7], [100, 200, 300, 400, 300, 200, 100]],
                [[1, 2], [1, 2]],
                [[3, 7], [10, 10]],
                [[1, 2, 3, 4, 5, 6, 7], [1, 1, 1, 1, 1, 1, 1]],
                [[4], [10]],
                [[7, 3], [10, 10]],
                [[7, 5, 3, 1, 6, 4, 2], [10, 10, 10, 9, 9, 9, 7]],
                [[2, 3, 5], [5, 3, 2]],
            ],
            [None, 500.0, 4000.0, 800.0, 4000.0, 4000.0, 7350.0, 2500.0],
        ]
    ]

    for line in testcase:
        [operations, arguments, expected] = line

        obj = None
        result = []
        for operation, argument in zip(operations, arguments):
            if operation == "Cashier":
                obj = Cashier(*argument)
                result.append(None)
            else:
                result.append(getattr(obj, operation)(*argument))

        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        # code here
        MODULO = 1000000007

        V = len(adj)

        # the graph is a DAG : topological order with Kahn's algorithm
        indegree = [0] * V
        for node in range(V):
            for neighbor in adj[node]:
                indegree[neighbor] += 1

        queue = deque(node for node in range(V) if indegree[node] == 0)
        order = []

        while queue:
            node = queue.popleft()
            order.append(node)

            for neighbor in adj[node]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # ways[x] : number of paths from x to v, computed from the end of the order,
        # so every neighbor is final before x is processed
        ways = [0] * V
        for node in reversed(order):
            ways[node] = 1 if node == v else 0

            for neighbor in adj[node]:
                ways[node] = (ways[node] + ways[neighbor]) % MODULO

        return ways[u]

        # Complexity analysis
        # Time : (V + E)
        # Space : (V + E)


def p2():
    # Problem 2 : POTD Geeksforgeeks Count Paths Between Two Vertices - https://www.geeksforgeeks.org/problems/possible-paths-between-2-vertices-1587115620/1

    testcase = [
        [[[1, 2, 4], [3, 4], [4], [2], []], 0, 4, 4],
        [[[1, 3], [2, 3], [3], []], 0, 3, 3],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.countPaths(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def swimInWater(self, grid: list[list[int]]) -> int:
        N = len(grid)

        # Dijkstra variant : the cost of a path is the highest cell on it,
        # always expand the cell that keeps this highest value the smallest
        heap = [(grid[0][0], 0, 0)]
        visited = [[False] * N for _ in range(N)]
        visited[0][0] = True

        while heap:
            time, row, col = heapq.heappop(heap)

            if row == N - 1 and col == N - 1:
                return time

            for next_row, next_col in (
                (row + 1, col),
                (row - 1, col),
                (row, col + 1),
                (row, col - 1),
            ):
                if (
                    0 <= next_row < N
                    and 0 <= next_col < N
                    and not visited[next_row][next_col]
                ):
                    visited[next_row][next_col] = True
                    heapq.heappush(
                        heap, (max(time, grid[next_row][next_col]), next_row, next_col)
                    )

        return 0

        # Complexity analysis
        # Time : O(N^2 Log(N))
        # Space : O(N^2)


def p3():
    # Problem 3 : NC150 Leetcode 778. Swim in Rising Water - https://leetcode.com/problems/swim-in-rising-water/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [
            [
                [0, 2],
                [1, 3],
            ],
            3,
        ],
        [
            [
                [0, 1, 2, 3, 4],
                [24, 23, 22, 21, 5],
                [12, 13, 14, 15, 16],
                [11, 17, 18, 19, 20],
                [10, 9, 8, 7, 6],
            ],
            16,
        ],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.swimInWater(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


if __name__ == "__main__":
    # Day 30 of November 2026

    p1()

    p2()

    p3()
