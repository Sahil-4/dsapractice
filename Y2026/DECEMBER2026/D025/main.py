class Solution1:
    def flipLights(self, n: int, presses: int) -> int:
        # the buttons repeat every 6 bulbs, so the first 6 bulbs describe the whole row
        M = min(n, 6)

        # for each button, which of the first M bulbs it flips (bulbs are numbered from 1)
        buttons = [
            [1] * M,
            [1 if (i + 1) % 2 == 0 else 0 for i in range(M)],
            [1 if (i + 1) % 2 == 1 else 0 for i in range(M)],
            [1 if (i + 1) % 3 == 1 else 0 for i in range(M)],
        ]

        # every bulb starts on, 1 means on
        states = {tuple([1] * M)}

        for _ in range(presses):
            nextStates = set()

            for state in states:
                for button in buttons:
                    nextState = []

                    for i in range(M):
                        nextState.append(state[i] ^ button[i])

                    nextStates.add(tuple(nextState))

            states = nextStates

        return len(states)

        # Complexity analysis
        # Time : O(presses * S * 4 * 6) where S <= 64 is the number of different states
        # Space : O(S)


def p1():
    # Problem 1 : POTD Leetcode 672. Bulb Switcher II - https://leetcode.com/problems/bulb-switcher-ii/description/?envType=daily-question&envId=2026-12-25

    testcase = [
        [1, 1, 2],
        [2, 1, 3],
        [3, 1, 4],
        [3, 0, 1],
        [3, 2, 7],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.flipLights(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        MOD = 10**9 + 7
        K = len(arr)

        terms = []

        for value in arr:
            terms.append(value % MOD)

        if n < K:
            return terms[n]

        # product of the last K terms without the zeros, and how many zeros are in those K terms
        product = 1
        zeros = 0

        for value in terms:
            if value == 0:
                zeros += 1
            else:
                product = product * value % MOD

        for i in range(K, n + 1):
            # the next term is the product of the last K terms
            if zeros > 0:
                newTerm = 0
            else:
                newTerm = product

            terms.append(newTerm)

            # slide the window : remove the oldest term, add the new one
            oldest = terms[i - K]

            if oldest == 0:
                zeros -= 1
            else:
                # dividing under the modulus = multiplying by the modular inverse
                product = product * pow(oldest, MOD - 2, MOD) % MOD

            if newTerm == 0:
                zeros += 1
            else:
                product = product * newTerm % MOD

        return terms[n]

        # Complexity analysis
        # Time : O(N log MOD) for the modular inverse at every step
        # Space : O(N)


def p2():
    # Problem 2 : POTD Geeksforgeeks Nth Term of Product Sequence - https://www.geeksforgeeks.org/problems/nth-term-in-product-of-previous-k-terms-series/1

    testcase = [
        [5, [1, 2], 32],
        [5, [1, 2, 3], 648],
        [7, [2, 3], 408146688],
        [1, [4, 5, 6], 5],
        [6, [0, 3], 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.findNthTerm(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


if __name__ == "__main__":
    # Day 25 of December 2026

    p1()

    p2()
