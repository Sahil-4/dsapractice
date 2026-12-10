import heapq
from collections import Counter, defaultdict, deque


class Solution1:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        N = len(nums)

        num2Indices: dict[int, list[int]] = dict()

        for index, num in enumerate(nums):
            if num not in num2Indices:
                num2Indices[num] = []
            num2Indices[num].append(index)

        for operation in operations:
            start = operation[0]
            end = operation[1]

            if end not in num2Indices:
                num2Indices[end] = []

            indices_list = list(num2Indices[start])
            num2Indices[end].extend(indices_list)

            num2Indices.pop(start)

        result = [0] * N
        for num, indices_list in num2Indices.items():
            for idx in indices_list:
                result[idx] = num

        return result

        # Complexity analysis
        # Time : O(M + N)
        # Space : O(N)


def p1():
    # Problem 1 : POTD Leetcode 2295. Replace Elements in an Array - https://leetcode.com/problems/replace-elements-in-an-array/?envType=daily-question&envId=2026-12-10

    testcase = [
        [[1, 2, 4, 6], [[1, 3], [4, 7], [6, 1]], [3, 2, 7, 1]],
        [[1, 2], [[1, 3], [2, 1], [3, 2]], [2, 1]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.arrayChange(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def shortCycle(self, adj: list[list[int]]) -> int:
        V = len(adj)
        shortest = float("inf")

        # breadth first search from every vertex : the first non-tree edge met closes a cycle of
        # length dist[u] + dist[v] + 1, and the minimum over all roots is the shortest cycle
        for root in range(V):
            dist = [-1] * V
            parent = [-1] * V
            dist[root] = 0
            queue = deque([root])

            while queue:
                node = queue.popleft()

                # deeper nodes cannot give a shorter cycle than the current best
                if 2 * dist[node] + 1 >= shortest:
                    break

                for neighbor in adj[node]:
                    if dist[neighbor] == -1:
                        dist[neighbor] = dist[node] + 1
                        parent[neighbor] = node
                        queue.append(neighbor)
                    elif neighbor != parent[node]:
                        shortest = min(shortest, dist[node] + dist[neighbor] + 1)

        return int(shortest) if shortest != float("inf") else -1

        # Complexity analysis
        # Time : O(V * (V + E))
        # Space : O(V)


def p2():
    # Problem 2 : POTD Geeksforgeeks Shortest Cycle - https://www.geeksforgeeks.org/problems/shortest-cycle/1

    testcase = [
        [[[1, 2], [0, 2], [0, 1, 3], [2]], 3],
        [[[1], [0, 2], [1, 3], [2]], -1],
        [[[1, 3], [0, 2], [1, 3], [0, 2]], 4],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.shortCycle(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


class Solution3:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        frequency = Counter(nums)

        # bucket sort : buckets[f] holds the numbers that appear exactly f times
        buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]
        for num, count in frequency.items():
            buckets[count].append(num)

        result = []
        for count in range(len(nums), 0, -1):
            for num in buckets[count]:
                result.append(num)

                if len(result) == k:
                    return result

        return result

        # Complexity analysis
        # Time : O(N)
        # Space : O(N)


def p3():
    # Problem 3 : NC150 Leetcode 347. Top K Frequent Elements - https://leetcode.com/problems/top-k-frequent-elements/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [[1, 1, 1, 2, 2, 3], 2, [1, 2]],
        [[1], 1, [1]],
        [[4, 4, 4, 5, 5, 6, 6, 6, 6], 2, [6, 4]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s3 = Solution3()
        result = s3.topKFrequent(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P3): result={result}")


class Twitter:
    FEED_SIZE = 10

    def __init__(self):
        self.clock = 0
        self.tweets: dict[int, list[tuple[int, int]]] = defaultdict(
            list
        )  # user -> [(time, tweetId)]
        self.following: dict[int, set[int]] = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.clock, tweetId))
        self.clock += 1

    def getNewsFeed(self, userId: int) -> list[int]:
        # k-way merge of the users' tweet lists, newest first : the heap holds one candidate
        # (the newest unseen tweet) per user, so at most FEED_SIZE pops are needed
        users = self.following[userId] | {userId}

        heap = []
        for user in users:
            if self.tweets[user]:
                index = len(self.tweets[user]) - 1
                time, tweet_id = self.tweets[user][index]
                heap.append((-time, tweet_id, user, index))
        heapq.heapify(heap)

        feed = []
        while heap and len(feed) < self.FEED_SIZE:
            _, tweet_id, user, index = heapq.heappop(heap)
            feed.append(tweet_id)

            if index > 0:
                time, previous_id = self.tweets[user][index - 1]
                heapq.heappush(heap, (-time, previous_id, user, index - 1))

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)

        # Complexity analysis
        # postTweet, follow, unfollow : O(1)
        # getNewsFeed : O(F + 10 * log F) where F = number of followees
        # Space : O(T + R) for T tweets and R follow relations


def p4():
    # Problem 4 : NC150 Leetcode 355. Design Twitter - https://leetcode.com/problems/design-twitter/description/?envType=problem-list-v2&envId=plakya4j

    testcase = [
        [
            [
                "Twitter",
                "postTweet",
                "getNewsFeed",
                "follow",
                "postTweet",
                "getNewsFeed",
                "unfollow",
                "getNewsFeed",
            ],
            [[], [1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]],
            [None, None, [5], None, None, [6, 5], None, [5]],
        ],
        [
            [
                "Twitter",
                "postTweet",
                "postTweet",
                "follow",
                "getNewsFeed",
                "follow",
                "getNewsFeed",
            ],
            [[], [2, 1], [1, 2], [1, 1], [1], [1, 2], [1]],
            [None, None, None, None, [2], None, [2, 1]],
        ],
    ]

    for operations, arguments, expected in testcase:
        twitter = None
        result = []

        for operation, argument in zip(operations, arguments):
            if operation == "Twitter":
                twitter = Twitter(*argument)
                result.append(None)
            else:
                result.append(getattr(twitter, operation)(*argument))

        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P4): result={result}")


if __name__ == "__main__":
    # Day 10 of December 2026

    p1()

    p2()

    p3()

    p4()
