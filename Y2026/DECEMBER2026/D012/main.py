class Solution1:
    def maxProduct(self, nums: list[int]) -> int:
        # find the two values with the largest absolute value
        largest1 = 0
        largest2 = 0

        for num in nums:
            if abs(num) > abs(largest1):
                largest2 = largest1
                largest1 = num
            elif abs(num) > abs(largest2):
                largest2 = num

        # replace some other element with -10^5 or 10^5 so that the product becomes positive
        product = largest1 * largest2

        if product < 0:
            return product * -100000

        return product * 100000

        # Complexity analysis
        # Time : O(N)
        # Space : O(1)


def p1():
    # Problem 1 : POTD Leetcode 3732. Maximum Product of Three Elements After One Replacement - https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/description/?envType=daily-question&envId=2026-12-12

    testcase = [
        [[-5, 7, 0], 3500000],
        [[-4, -2, -1, -3], 1200000],
        [[0, 10, 0], 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.maxProduct(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        V = len(adj)

        if V == 1:
            return [0]

        degree = [len(neighbors) for neighbors in adj]
        leaves = [node for node in range(V) if degree[node] == 1]
        remaining = V

        # peel the leaves layer by layer : the last one or two nodes left are the centres of the
        # tree, and rooting there gives the minimum height
        while remaining > 2:
            remaining -= len(leaves)
            next_leaves = []

            for leaf in leaves:
                for neighbor in adj[leaf]:
                    degree[neighbor] -= 1

                    if degree[neighbor] == 1:
                        next_leaves.append(neighbor)

            leaves = next_leaves

        return sorted(leaves)

        # Complexity analysis
        # Time : O(V + E log V) (sorting at most two nodes, so O(V))
        # Space : O(V)


def p2():
    # Problem 2 : POTD Geeksforgeeks Minimum Height Roots - https://www.geeksforgeeks.org/problems/minimum-height-roots/1

    testcase = [
        [5, [[1], [0, 2], [1, 3], [2, 4], [3]], [2]],
        [4, [[1], [0, 2], [1, 3], [2]], [1, 2]],
        [4, [[1, 2, 3], [0], [0], [0]], [0]],
        [1, [[]], [0]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.minHeightRoot(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        # cars closest to the target first : a car can only be blocked by one ahead of it
        cars = sorted(zip(position, speed), reverse=True)

        fleets = 0
        slowest_arrival = 0.0

        for start, velocity in cars:
            arrival = (target - start) / velocity

            # arriving later than the fleet in front means this car never catches it
            if arrival > slowest_arrival:
                fleets += 1
                slowest_arrival = arrival

        return fleets

        # Complexity analysis
        # Time : O(N log N)
        # Space : O(N)


def p3():
    # Problem 3 : NC150 Leetcode 853. Car Fleet - https://leetcode.com/problems/car-fleet/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3], 3],
        [10, [3], [3], 1],
        [100, [0, 2, 4], [4, 2, 1], 1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.carFleet(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


class Solution4:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low, high = 1, max(piles)

        # smallest speed that finishes within h hours : the hours needed fall as speed rises
        while low < high:
            speed = (low + high) // 2
            hours = sum((pile + speed - 1) // speed for pile in piles)

            if hours <= h:
                high = speed
            else:
                low = speed + 1

        return low

        # Complexity analysis
        # Time : O(N log M) where M = max(piles)
        # Space : O(1)


def p4():
    # Problem 4 : NC150 Leetcode 875. Koko Eating Bananas - https://leetcode.com/problems/koko-eating-bananas/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[3, 6, 7, 11], 8, 4],
        [[30, 11, 23, 4, 20], 5, 30],
        [[30, 11, 23, 4, 20], 6, 23],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s4 = Solution4()
        result = s4.minEatingSpeed(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P4): result={result}")


if __name__ == "__main__":
    # Day 12 of December 2026

    p1()

    p2()

    p3()

    p4()
