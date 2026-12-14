'''
Approach: Dynamic Programming (Bottom-Up)

The problem asks us to find the minimum path sum from the top to the bottom of a triangle.

You can move from index i in the current row to either:
- Index i in the next row.
- Index i + 1 in the next row.

######################################################################################################################################################################
1. Understanding the problem

Consider this example:
    triangle = [
        [2],
        [3, 4],
        [6, 5, 7],
        [4, 1, 8, 3]
    ]

One possible path is:
       2
      3  4
     6  5  7
    4  1  8  3

The minimum path is:        2 ➜ 3 ➜ 5 ➜ 1
Sum:    2 + 3 + 5 + 1 = 11
Answer: 11

######################################################################################################################################################################
2. Define DP

Let's define:
    dp[i][j] = Minimum path sum from position (i,j) to the bottom

In other words, we are calculating the minimum cost to reach the bottom, starting from each individual position.

Since we want the minimum path starting from the top:
    answer = dp[0][0]

######################################################################################################################################################################
3. Recurrence relation

From position (i, j), we have two choices:
    1. Move to (i + 1, j).
    2. Move to (i + 1, j + 1).
We choose whichever gives the minimum path sum.
    dp[i][j] = triangle[i][j] + min(dp[i + 1][j], dp[i + 1][j + 1])

######################################################################################################################################################################
4. Base case

The last row contains no further choices.
Therefore:
    dp[n-1][j] = triangle[n-1][j]

We simply copy the last row into our DP array.

######################################################################################################################################################################
5. Dry run

Initially:
triangle = [
    [2],
    [3, 4],
    [6, 5, 7],
    [4, 1, 8, 3]
]

Step 1: Initialize the last row
    dp = [
        [0],
        [0, 0],
        [0, 0, 0],
        [4, 1, 8, 3]
    ]

Step 2: Calculate the second-last row

For 6:      6 + min(4,1) = 7
For 5:      5 + min(1,8) = 6
For 7:      7 + min(8,3) = 10

DP becomes:
    dp = [
        [0],
        [0, 0],
        [7, 6, 10],
        [4, 1, 8, 3]
    ]

Step 3: Calculate the second row

For 3:      3 + min(7,6) = 9
For 4:      4 + min(6,10) = 10

DP becomes:
dp = [
    [0],
    [9, 10],
    [7, 6, 10],
    [4, 1, 8, 3]
]

Step 4: Calculate the first row

For 2:      2 + min(9,10) = 11

Final DP:
dp = [
    [11],
    [9, 10],
    [7, 6, 10],
    [4, 1, 8, 3]
]

Answer = 11

######################################################################################################################################################################
6. Python solution



class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:

        n = len(triangle)

        dp = [[0] * len(row) for row in triangle]

        # Base case: last row
        dp[n-1] = triangle[n-1][:]

        # Bottom-up DP
        for i in range(n-2, -1, -1):
            for j in range(len(triangle[i])):

                dp[i][j] = triangle[i][j] + min(
                    dp[i + 1][j],
                    dp[i + 1][j + 1]
                )

        return dp[0][0]

######################################################################################################################################################################
7. Complexity analysis

Let n be the number of rows.

Time Complexity:  O(n^2)

The triangle contains:
    1 + 2 + 3 +  . . . + n = n(n + 1) / 2

We visit every element exactly once.
Therefore:      O(n^2)

Space Complexity:  O(n^2)

We create a DP triangle with the same dimensions as the input.

######################################################################################################################################################################
8. Can we optimize space?

Yes!
We don't actually need the entire DP triangle.
Notice that while calculating row i, we only need row i + 1.
So we can use a single array.

class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:

        dp = triangle[-1][:]

        for i in range(len(triangle)-2, -1, -1):
            for j in range(len(triangle[i])):

                dp[j] = triangle[i][j] + min(
                    dp[j],
                    dp[j + 1]
                )

        return dp[0]

Complexity:
- Time:  O(n^2)
- Space:  O(n)

######################################################################################################################################################################
Top-Down DP
######################################################################################################################################################################

We'll keep the same DP definition, but solve it using recursion + memoization.

class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:

        n = len(triangle)

        memo = {}

        def dp(i, j):

            # Base case
            if i == n - 1:
                return triangle[i][j]

            # Memoization
            if (i, j) in memo:
                return memo[(i, j)]

            # Recurrence
            down = dp(i + 1, j)
            diagonal = dp(i + 1, j + 1)

            memo[(i, j)] = triangle[i][j] + min(down, diagonal)

            return memo[(i, j)]

        return dp(0, 0)


######################################################################################################################################################################
5. Dry run

Input:
triangle = [
    [2],
    [3, 4],
    [6, 5, 7],
    [4, 1, 8, 3]
]

The recursion starts at (0,0).

                             2
                           (0,0)
                          /     \
                         /       \
                        3         4
                      (1,0)     (1,1)
                      /   \     /   \
                     /     \   /     \
                    6       5 5       7
                  (2,0) (2,1) (2,1) (2,2)
                    |      |    |      |
                    |      |    |      |
                  4,1    1,8  1,8    8,3
                  (3,0) (3,1) (3,1) (3,2)/(3,3)


    Calculate minimum path cost from bottom to top:

    dp(2,0) = 6 + min(4, 1)  = 7
    dp(2,1) = 5 + min(1, 8)  = 6
    dp(2,2) = 7 + min(8, 3)  = 10

    dp(1,0) = 3 + min(7, 6)  = 9
    dp(1,1) = 4 + min(6, 10) = 10

    dp(0,0) = 2 + min(9, 10) = 11

    Final Answer = 11

    Minimum path:       2 -> 3 -> 5 -> 1
    Minimum path sum = 2 + 3 + 5 + 1 = 11

The important thing to notice is that the recursion explores both possible directions, while memoization prevents recalculating the same position.

######################################################################################################################################################################
6. Complexity analysis

Let n be the number of rows.

| Complexity      | Value        | Reason                           |
| --------------- | ------------ | -------------------------------- |
| Time            |  O(n^2)      | Each position is calculated once |
| Space           |  O(n^2)      | Memoization stores each position |
| Recursion stack |  O(n)        | Maximum recursion depth is n     |

######################################################################################################################################################################
7. Top-Down vs Bottom-Up

| Aspect         | Top-Down                | Bottom-Up            |
| -------------- | ----------------------- | -------------------- |
| Approach       | Recursion + memoization | Iteration            |
| Starting point | Top                     | Bottom               |
| Calculation    | On demand               | Every position       |
| DP answer      | dp(0,0)                 | dp[0][0]             |
| Space          |  O(n^2)                 | O(n) optimized       |

######################################################################################################################################################################
LeetCode 120. Triangle – Brute Force (Without DP)
######################################################################################################################################################################

Let's solve this using pure recursion, without memoization.

class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:

        n = len(triangle)

        def solve(i, j):

            # Base case: reached last row
            if i == n - 1:
                return triangle[i][j]

            down = solve(i + 1, j)
            diagonal = solve(i + 1, j + 1)

            return triangle[i][j] + min(down, diagonal)

        return solve(0, 0)

######################################################################################################################################################################
3. Time complexity derivation

This is the interesting part.
At every level, each recursive call generates 2 new recursive calls.

    Let's look at the recursion tree:

                        (0,0)
                       /     \
                      /       \
                  (1,0)       (1,1)
                  /   \       /   \
                 /     \     /     \
             (2,0)   (2,1) (2,1)   (2,2)


    Recursion tree levels:
    Level 0:                 (0,0)
                           1 call

    Level 1:           (1,0)     (1,1)
                           2 calls

    Level 2:        (2,0) (2,1) (2,1) (2,2)
                           4 calls

    Total calls = 1 + 2 + 4 = 7

    Important observation:

    (2,1) is calculated twice because it can be
    reached through two different paths:

    Path 1: (0,0) -> (1,0) -> (2,1)
    Path 2: (0,0) -> (1,1) -> (2,1)

    This is called an overlapping subproblem.

    Without DP:        (2,1) is calculated multiple times.
    With Top-Down DP:        (2,1) is calculated once and its result is cached.


The number of recursive calls at each level:

| Level | Number of calls |
| ----- | --------------- |
| 0     | 1               |
| 1     | 2               |
| 2     | 4               |
| 3     | 8               |
| 4     | 16              |
| ...   | ...             |
| n-1   | 2^{n-1}         |

Total calls:
1 + 2 + 4 + 8 +  . . . + 2^{n-1}

Using the geometric series formula:

T(n)= 2^(n) - 1 / 2 - 1

Therefore:      O(2^n)

######################################################################################################################################################################
4. Space complexity

Maximum recursion depth is equal to the number of rows. O(n)

This is the recursion stack space. We aren't storing any additional DP or memoization array.

######################################################################################################################################################################
5. Why do we need DP here?

Consider this position:
       2
      3  4
     6  5  7

Position (2,1) can be reached through two different paths:
- (0,0) → (1,0) → (2,1)
- (0,0) → (1,1) → (2,1)
Both paths invoke the recursive function for the same position (2,1).
The function calculates the same minimum remaining path sum again.
This is our overlapping subproblem.

With memoization, we calculate (2,1) once and reuse its result.
| Approach              | Time         | Space        |
| --------------------- | ------------ | ------------ |
| Brute force recursion |  O(2^n)      |  O(n)        |
| Top-Down DP           |  O(n^2)      |  O(n^2)      |
| Bottom-Up DP          |  O(n^2)      |  O(n)        |

Key takeaway: The brute-force solution explores every possible path. DP optimizes it by recognizing that multiple paths can lead to the same position, so we don't need to solve the same subproblem repeatedly.
'''
from typing import List

class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:

        dp = triangle[-1][:]

        for i in range(len(triangle)-2, -1, -1):
            for j in range(len(triangle[i])):

                dp[j] = triangle[i][j] + min(
                    dp[j],
                    dp[j + 1]
                )

        return dp[0]


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        # Example 1: Standard triangle
        ([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]], 11),

        # Example 2: Single element
        ([[-10]], -10),

        # Edge case: Two rows
        ([[1], [2, 3]], 3),

        # Edge case: All positive numbers
        ([[1], [2, 3], [4, 5, 6]], 7),

        # Edge case: All negative numbers
        ([[-1], [-2, -3], [-4, -5, -6]], -10),

        # Edge case: All zeros
        ([[0], [0, 0], [0, 0, 0]], 0),

        # Edge case: Minimum path is on the right side
        ([[1], [9, 2], [9, 9, 3], [9, 9, 9, 4]], 10),

        # Edge case: Minimum path is on the left side
        ([[1], [2, 9], [3, 9, 9], [4, 9, 9, 9]], 10),

        # Edge case: Minimum path zigzags
        ([[5], [9, 1], [2, 9, 9], [9, 1, 9, 9]], 9),

        # Edge case: Negative and positive numbers mixed
        ([[5], [-10, 10], [10, -20, 10], [10, 10, -30, 10]], -55),

        # Edge case: Larger triangle
        ([[1], [2, 3], [4, 5, 6], [7, 8, 9, 10],
          [11, 12, 13, 14, 15]], 25),
    ]

    for i, (triangle, expected) in enumerate(test_cases, 1):
        result = solution.minimumTotal(triangle)

        status = "PASS" if result == expected else "FAIL"

        print(f"Test Case {i}: {status}")
        print(f"Input:    {triangle}")
        print(f"Expected: {expected}")
        print(f"Actual:   {result}")
        print("-" * 50)