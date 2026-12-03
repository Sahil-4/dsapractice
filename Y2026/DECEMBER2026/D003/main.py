from collections import deque
from typing import List, Any, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    @staticmethod
    def from_list(arr: List[Optional[int]]) -> Optional["TreeNode"]:
        if not arr or arr[0] is None:
            return None

        root = TreeNode(arr[0])
        q: deque[TreeNode] = deque([root])

        i = 1
        while q and i < len(arr):
            node = q.popleft()

            if i < len(arr) and arr[i] is not None:
                node.left = TreeNode(arr[i])
                q.append(node.left)
            i += 1

            if i < len(arr) and arr[i] is not None:
                node.right = TreeNode(arr[i])
                q.append(node.right)
            i += 1

        return root

    def to_list(self) -> List[Any]:
        result = []
        q = deque([self])

        while q:
            node = q.popleft()

            if node:
                result.append(node.val)
                q.append(node.left)
                q.append(node.right)
            else:
                result.append(None)

        # remove trailing None values
        while result and result[-1] is None:
            result.pop()

        return result


class Solution1:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        # every item without a group becomes a group of its own
        group = group[:]
        total_groups = m
        for i in range(n):
            if group[i] == -1:
                group[i] = total_groups
                total_groups += 1

        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n
        group_graph = [[] for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        for item in range(n):
            for before in beforeItems[item]:
                # before must come first : edge before -> item
                item_graph[before].append(item)
                item_indegree[item] += 1

                # items of different groups also order their groups
                if group[before] != group[item]:
                    group_graph[group[before]].append(group[item])
                    group_indegree[group[item]] += 1

        def topological_sort(graph: list[list[int]], indegree: list[int]) -> list[int]:
            queue = deque(i for i in range(len(graph)) if indegree[i] == 0)
            order = []

            while queue:
                node = queue.popleft()
                order.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return order

        item_order = topological_sort(item_graph, item_indegree)
        group_order = topological_sort(group_graph, group_indegree)

        # a cycle among items or among groups means no valid order exists
        if len(item_order) < n or len(group_order) < total_groups:
            return []

        # items sorted by the item order, then written out group by group in group order
        items_in_group = [[] for _ in range(total_groups)]
        for item in item_order:
            items_in_group[group[item]].append(item)

        result = []
        for g in group_order:
            result.extend(items_in_group[g])

        return result

        # Complexity analysis
        # Time : O(N + M + E), E = total length of beforeItems
        # Space : O(N + M + E)


def p1():
    # Problem 1 : POTD Leetcode 1203. Sort Items by Groups Respecting Dependencies - https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/description/?envType=daily-question&envId=2026-12-03

    # any valid order is accepted by Leetcode, expected values below are
    # the order produced by this implementation
    testcase = [
        [
            8,
            2,
            [-1, -1, 1, 0, 0, 1, 0, -1],
            [[], [6], [5], [6], [3, 6], [], [], []],
            [6, 3, 4, 5, 2, 0, 7, 1],
        ],
        [
            8,
            2,
            [-1, -1, 1, 0, 0, 1, 0, -1],
            [[], [6], [5], [6], [3], [], [4], []],
            [],
        ],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.sortItems(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def graphColoring(self, adj: list[list[int]], m: int) -> bool:
        V = len(adj)
        color = [-1] * V

        def place(vertex: int) -> bool:
            if vertex == V:
                return True

            for c in range(m):
                # c is allowed when no neighbor already uses it
                if all(color[neighbor] != c for neighbor in adj[vertex]):
                    color[vertex] = c

                    if place(vertex + 1):
                        return True

                    color[vertex] = -1

                # first vertex : all colors are interchangeable, trying one is enough
                if vertex == 0:
                    break

            return False

        return place(0)

        # Complexity analysis
        # Time : O(M^V) in the worst case, pruned by the neighbor check
        # Space : O(V)


def p2():
    # Problem 2 : POTD Geeksforgeeks M-Coloring Problem - https://www.geeksforgeeks.org/problems/m-coloring-problem-1587115620/1

    testcase = [
        [[[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]], 3, True],
        [[[1, 2, 3], [0, 2, 3], [0, 1, 3], [0, 1, 2]], 3, False],
        [[[], []], 1, True],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.graphColoring(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        # level order, "N" marks a missing child, values separated by commas
        if root is None:
            return ""

        values = []
        queue: deque[Optional[TreeNode]] = deque([root])

        while queue:
            node = queue.popleft()

            if node is None:
                values.append("N")
                continue

            values.append(str(node.val))
            queue.append(node.left)
            queue.append(node.right)

        return ",".join(values)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None

        values = data.split(",")
        root = TreeNode(int(values[0]))
        queue = deque([root])

        i = 1
        while queue:
            node = queue.popleft()

            if values[i] != "N":
                node.left = TreeNode(int(values[i]))
                queue.append(node.left)
            i += 1

            if values[i] != "N":
                node.right = TreeNode(int(values[i]))
                queue.append(node.right)
            i += 1

        return root

    # Complexity analysis
    # Time : O(N) for both
    # Space : O(N)


# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))


def p3():
    # Problem 3 : NC150 Leetcode 297. Serialize and Deserialize Binary Tree - https://leetcode.com/problems/serialize-and-deserialize-binary-tree/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[1, 2, 3, None, None, 4, 5], [1, 2, 3, None, None, 4, 5]],
        [[], []],
        [[1], [1]],
        [[-1, 0, 1, None, -2, 3], [-1, 0, 1, None, -2, 3]],
    ]

    for line in testcase:
        [arr, expected] = line

        # round trip : serialize the tree, then rebuild it from the string
        codec = Codec()
        data = codec.serialize(TreeNode.from_list(arr))
        root = codec.deserialize(data)

        result = root.to_list() if root else []
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}, serialized={data!r}")


if __name__ == "__main__":
    # Day 3 of December 2026

    p1()

    p2()

    p3()
