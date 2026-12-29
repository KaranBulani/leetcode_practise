'''
We need to find the largest square consisting entirely of 1s and return its area.

######################################################################################################################################################################
1. DP definition

Let's define:
     dp[i][j] = maximum side length of a square ending at (i,j)
In other words, (i, j) represents the bottom-right corner of the square.

For example:
Left Matrix (Input): [
    [0, 0, 1, 0],
    [0, 1, 1, 1],
    [1, 1, 1, 1],
    [0, 1, 1, 1]
]

Right Matrix (DP): [
    [0, 0, 1, 0],
    [0, 1, 1, 1],
    [1, 1, 2, 2],
    [0, 1, 2, "3"]
]

A 3 × 3 square of all 1s in the input matrix. Points to dp[3][3] = 3, representing the largest square size ending at that cell.

######################################################################################################################################################################
2. DP transitions

We have three neighboring cells to consider:
- Top: dp[i - 1][j]
- Left: dp[i][j - 1]
- Top left: dp[i - 1][j - 1]

### Case 1: Current cell is 0

    If matrix[i][j] == "0":
    dp[i][j] = 0
    Because we cannot form a square containing only 1s.

### Case 2: Current cell is 1

If matrix[i][j] == "1":
 dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])

Why minimum?

Suppose the three neighboring DP values are:
- Top = 3
- Left = 2
- Top-left = 3

The maximum square we can extend is limited by the smallest of these three values.

Therefore:
 dp[i][j] = 1 + min(3, 2, 3) = 3

The current cell creates a square of side length 3.
This is the important intuition: all three neighboring regions must support the square. The smallest one determines how large the square can grow.

######################################################################################################################################################################
3. Example walkthrough

Input:
matrix = [
    ["1","0","1","0","0"],
    ["1","0","1","1","1"],
    ["1","1","1","1","1"],
    ["1","0","0","1","0"]
]

We construct a DP matrix.

Original Matrix: [
    [1, 0, 1, 0, 0],
    [1, 0, 1, 1, 1],
    [1, 1, 1, 1, 1],
    [1, 0, 0, 1, 0]
]

DP Matrix: [
    [1, 0, 1, 0, 0],
    [1, 0, 1, 1, 1],
    [1, 1, 1, 2, 2],
    [1, 0, 0, 1, 0]
]

Maximum square size: 2 × 2
Maximum square area: 4

Each DP cell stores the largest square side length ending at that position.
The maximum DP value is 2.

Therefore:
 Maximum area= 2^2 = 4

######################################################################################################################################################################
4. Python implementation (2D DP)


class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        m, n = len(matrix), len(matrix[0])
        dp = [[0] * n for _ in range(m)]

        max_side = 0
        for i in range(m):
            for j in range(n):

                if matrix[i][j] == "1":

                    if i == 0 or j == 0:
                        dp[i][j] = 1

                    else:
                        dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])

                    max_side = max(max_side, dp[i][j])
        return max_side * max_side

######################################################################################################################################################################
5. Complexity analysis

Let m be the number of rows and n be the number of columns.

| Operation               | Complexity                              |
| ----------------------- | --------------------------------------- |
| Initialize DP matrix    | O(m × n)                                |
| Iterate through matrix  | O(m × n)                                |
| Calculate each DP state | O(1)                                    |
| Find maximum            | O(1) per cell, tracked during iteration |

- Time complexity: O(m × n)
- Space complexity: O(m × n)

We can further optimize space to O(n) using a single DP array.

######################################################################################################################################################################
6. Important takeaway

Compare this with other DP problems you've been practising:

- dp[i][j] represents a state ending at a particular cell.
- Each state depends on previously computed neighboring states.
- The min() operation ensures that all three neighboring regions can support the square.

######################################################################################################################################################################
                                                                        TOP DOWN DP
######################################################################################################################################################################

class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        m, n = len(matrix), len(matrix[0])
        memo = {}
        def dfs(i, j):
            if i < 0 or j < 0:
                return 0
            if (i, j) in memo:
                return memo[(i, j)]
            if matrix[i][j] == "0":
                return 0

            top = dfs(i - 1, j)
            left = dfs(i, j - 1)
            diagonal = dfs(i - 1, j - 1)

            memo[(i, j)] = 1 + min(top, left, diagonal)

            return memo[(i, j)]

        max_side = 0

        for i in range(m):
            for j in range(n):
                max_side = max(max_side, dfs(i, j))

        return max_side  2


######################################################################################################################################################################
3. Understanding the recursion

Consider:
matrix = [
    ["1", "1"],
    ["1", "1"]
]

We call:
dfs(1, 1)

Its dependencies are:
                 dfs(1,1)
                /    |    \
               /     |     \
          dfs(0,1) dfs(1,0) dfs(0,0)
Each of these three calls returns 1.

Therefore:
 dfs(1, 1) = 1 + min(1, 1, 1) = 2
The maximum square side is 2, so the answer is 4.

######################################################################################################################################################################
4. Complexity

| Metric            | Complexity |
| ----------------- | ---------- |
| Time              | O(m × n)   |
| Memoization space | O(m × n)   |
| Recursion stack   | O(m + n)   |

The recursion stack is O(m  +n) because each recursive path decreases row or column indices until reaching a boundary.

######################################################################################################################################################################
5. One important observation

Unlike many Top-Down DP problems where we start recursion from (0,0) and reach the destination, here we need to evaluate every cell as a possible bottom-right corner.

That's why we use:
for i in range(m):
    for j in range(n):
        dfs(i, j)

Memoization ensures that each cell's state is calculated only once.

######################################################################################################################################################################
Now, Which recursive calls are repeating, and what work are we avoiding through memoization?

Let's use a slightly larger matrix to understand.
######################################################################################################################################################################
1. Consider this matrix

matrix = [
    ["1", "1", "1"],
    ["1", "1", "1"],
    ["1", "1", "1"]
]


Suppose we call:


dfs(2, 2)


Its recursive dependencies are:


                 dfs(2,2)
                /   |   \
               /    |    \
          dfs(1,2) dfs(2,1) dfs(1,1)


Now let's expand the calls.

######################################################################################################################################################################
2. Where does repeated work happen?

Consider dfs(1,2):
             dfs(1,2)
            /   |   \
       dfs(0,2) dfs(1,1) dfs(0,1)

And dfs(2,1):
             dfs(2,1)
            /   |   \
       dfs(1,1) dfs(2,0) dfs(1,0)

Notice something?

Repeated State
dfs(1,1) is calculated twice!

It is needed by both dfs(1,2) and dfs(2,1).

Dependency diagram:
dfs(1,2)          dfs(2,1)
    ↓                 ↓
  dfs(1,1)          dfs(1,1)

Key takeaway: dfs(1,1) is a repeated computation (overlapping subproblem), which can be optimized using Dynamic Programming (memoization).
This is overlapping subproblems.

Without memoization, we calculate dfs(1,1) again even though we have already calculated it.

'''
class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        pass

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        # Example 1: Standard case
        (
            [
                ["1", "0", "1", "0", "0"],
                ["1", "0", "1", "1", "1"],
                ["1", "1", "1", "1", "1"],
                ["1", "0", "0", "1", "0"]
            ],
            4
        ),

        # Example 2: Diagonal ones, no 2x2 square
        (
            [
                ["0", "1"],
                ["1", "0"]
            ],
            1
        ),

        # Example 3: Single zero
        (
            [["0"]],
            0
        ),

        # Edge Case 4: Single one
        (
            [["1"]],
            1
        ),

        # Edge Case 5: All zeros
        (
            [
                ["0", "0", "0"],
                ["0", "0", "0"],
                ["0", "0", "0"]
            ],
            0
        ),

        # Edge Case 6: All ones (3x3)
        (
            [
                ["1", "1", "1"],
                ["1", "1", "1"],
                ["1", "1", "1"]
            ],
            9
        ),

        # Edge Case 7: Single row
        (
            [["1", "1", "1", "1", "1"]],
            1
        ),

        # Edge Case 8: Single column
        (
            [
                ["1"],
                ["1"],
                ["1"],
                ["1"]
            ],
            1
        ),

        # Edge Case 9: Rectangular matrix (more columns)
        (
            [
                ["1", "1", "1", "1"],
                ["1", "1", "1", "1"]
            ],
            4
        ),

        # Edge Case 10: Rectangular matrix (more rows)
        (
            [
                ["1", "1"],
                ["1", "1"],
                ["1", "1"],
                ["1", "1"]
            ],
            4
        ),

        # Edge Case 11: Largest square surrounded by zeros
        (
            [
                ["0", "0", "0", "0", "0"],
                ["0", "1", "1", "1", "0"],
                ["0", "1", "1", "1", "0"],
                ["0", "1", "1", "1", "0"],
                ["0", "0", "0", "0", "0"]
            ],
            9
        ),

        # Edge Case 12: Multiple possible squares of same size
        (
            [
                ["1", "1", "0", "1", "1"],
                ["1", "1", "0", "1", "1"],
                ["0", "0", "0", "0", "0"]
            ],
            4
        ),

        # Edge Case 13: Almost a 3x3 square, one missing cell
        (
            [
                ["1", "1", "1"],
                ["1", "1", "1"],
                ["1", "1", "0"]
            ],
            4
        ),

        # Edge Case 14: Largest square not starting at first row/column
        (
            [
                ["0", "0", "0", "0"],
                ["0", "1", "1", "1"],
                ["0", "1", "1", "1"],
                ["0", "1", "1", "1"]
            ],
            9
        ),

        # Edge Case 15: 4x4 all ones
        (
            [
                ["1", "1", "1", "1"],
                ["1", "1", "1", "1"],
                ["1", "1", "1", "1"],
                ["1", "1", "1", "1"]
            ],
            16
        ),
    ]

    for i, (matrix, expected) in enumerate(test_cases, 1):
        result = solution.maximalSquare(matrix)
        status = "PASS" if result == expected else "FAIL"

        print(f"Test Case {i}: {status}")
        print(f"Expected: {expected}, Got: {result}")
        print("-" * 40)