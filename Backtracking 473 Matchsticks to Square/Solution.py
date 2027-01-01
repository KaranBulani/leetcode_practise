'''
Approach: Backtracking + Pruning

The key observation is that we need to distribute all matchsticks into 4 groups such that every group has the same sum.

######################################################################################################################################################################
1. Observations

Suppose:
	matchsticks = [1, 1, 2, 2, 2]

Total sum:
	1 + 1 + 2 + 2 + 2 = 8

Since we need 4 equal sides:
	target = 8 / 4 = 2

Therefore, we need to create four groups:
	[2], [2], [2], [1, 1]

Before starting backtracking, we can apply two optimizations:
1. If total % 4 != 0, return False.
2. If the largest matchstick is greater than target, return False.

######################################################################################################################################################################
2. Backtracking intuition

We maintain four sides:
	sides = [0, 0, 0, 0]

For every matchstick, we have four possible choices:
- Put it on side 0.
- Put it on side 1.
- Put it on side 2.
- Put it on side 3.

However, we only place a matchstick if doing so doesn't make the current side exceed the target.

The most important pruning condition is:

	if sides[j] + matchsticks[i] > target:
		continue

This ensures we never create an invalid side.

######################################################################################################################################################################
3. Python solution

class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        total = sum(matchsticks)
        if total % 4 != 0:
            return False

        target = total // 4
		matchsticks.sort(reverse=True)
        if matchsticks[0] > target:
            return False

        sides = [0] * 4

        def backtrack(i: int) -> bool:

            # All matchsticks have been used.
            if i == len(matchsticks):
                return True

            for j in range(4):

                # Pruning: side cannot exceed target.
                if sides[j] + matchsticks[i] > target:
                    continue

                sides[j] += matchsticks[i]

                if backtrack(i + 1):
                    return True

                # Backtrack
                sides[j] -= matchsticks[i]

                # Symmetry pruning:
                # No need to try another empty side. As current was empty and it didnt work
                if sides[j] == 0:
                    break

            return False
        return backtrack(0)

######################################################################################################################################################################
4. Dry run

Consider:
	matchsticks = [1, 1, 2, 2, 2]

Target = 2.

Initially:	sides = [0, 0, 0, 0]

One possible execution:
| Matchstick | Side selected | Sides        |
| ---------- | ------------- | ------------ |
| 2          | 0             | [2, 0, 0, 0] |
| 2          | 1             | [2, 2, 0, 0] |
| 2          | 2             | [2, 2, 2, 0] |
| 1          | 3             | [2, 2, 2, 1] |
| 1          | 3             | [2, 2, 2, 2] |

All matchsticks have been used.

Return True.

######################################################################################################################################################################
5. Why do we need symmetry pruning?

Consider:
	sides = [2, 0, 0, 0]

Suppose the current matchstick is 1.

We have three empty sides.

Trying to place 1 on side 1:
	[2, 1, 0, 0]

If this eventually fails, trying side 2:
	[2, 0, 1, 0]
is equivalent.

The sides are interchangeable because they have identical sums.

Therefore:
	if sides[j] == 0:
		break

After backtracking, this prevents trying another equivalent empty side.
We also sort matchsticks in descending order so that larger matchsticks are placed first, helping us discover impossible configurations earlier.

######################################################################################################################################################################
6. Complexity analysis

Let n be the number of matchsticks.

- Time complexity: O(4^n) worst case.
- Auxiliary space: O(n) recursion stack, excluding sorting.

The pruning strategies significantly reduce the practical search space.

######################################################################################################################################################################
7. Important learning points

There are three important concepts in this problem:

1. Constraint pruning: Never allow a side's sum to exceed the target.
2. Sorting: Place larger elements first to detect invalid configurations early.
3. Symmetry pruning: Avoid exploring equivalent states when multiple sides have identical sums.

One important distinction: We only return True after all matchsticks have been assigned. Having four sides with the correct sums is not enough if some matchsticks remain unused.

This is the fundamental backtracking pattern for LeetCode 473.
'''


class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        total = sum(matchsticks)
        if total % 4 != 0:
            return False

        target = total // 4
        matchsticks.sort(reverse=True)

        if matchsticks[0] > target:
            return False

        sides = [0] * 4

        def backtrack(i: int) -> bool:

            # All matchsticks have been used.
            if i == len(matchsticks):
                return True

            for j in range(4):

                # Pruning: side cannot exceed target.
                if sides[j] + matchsticks[i] > target:
                    continue

                sides[j] += matchsticks[i]

                if backtrack(i + 1):
                    return True

                # Backtrack
                sides[j] -= matchsticks[i]

                # Symmetry pruning:
                # No need to try another empty side. As current was empty and it didnt work
                if sides[j] == 0:
                    break

            return False

        return backtrack(0)
    
if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        # Examples from LeetCode
        ([3, 3, 3, 3, 4], False),
        ([1, 1, 2, 2, 2], True),

        # Edge cases
        ([1], False),                         # Only one matchstick
        ([1, 1, 1], False),                   # Fewer than 4 matchsticks
        ([1, 1, 1, 1], True),                 # Four equal matchsticks
        ([5, 5, 5, 5], True),                 # Four larger equal matchsticks

        # All matchsticks have equal lengths
        ([2, 2, 2, 2, 2, 2, 2, 2], True),
        ([3, 3, 3, 3, 3, 3, 3], False),

        # Different combinations
        ([1, 1, 1, 1, 2, 2, 2, 2], True),
        ([1, 1, 1, 1, 3, 3, 3, 3], True),
        ([1, 1, 2, 2, 3, 3, 4, 4], False),
        ([1, 2, 2, 2, 2, 3, 3], False),

        # Cannot form a square
        ([1, 1, 1, 2, 2, 2], False),
        ([1, 1, 1, 1, 1, 1, 1, 3], False),
        ([10, 10, 10, 10, 10, 10, 10, 10, 10], False),

        # Larger combinations
        ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], True),
        ([4, 3, 2, 3, 5, 2, 1], True),
        ([5, 5, 5, 5, 4, 4, 4, 4], True),

        # Large values
        ([100000000, 100000000, 100000000, 100000000], True),
        ([100000000, 100000000, 100000000, 99999999], False),
    ]

    for i, (matchsticks, expected) in enumerate(test_cases, 1):
        result = solution.makesquare(matchsticks)

        status = "PASS" if result == expected else "FAIL"

        print(f"Test Case {i}: {status}")
        print(f"Input:    {matchsticks}")
        print(f"Expected: {expected}")
        print(f"Actual:   {result}")
        print("-" * 60)