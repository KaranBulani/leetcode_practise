"""
Approach: Binary Search

Given a non-negative integer x, return the integer square root of x, rounded down.
We need to find the largest integer mid such that:      mid^2 <= x
We can solve this efficiently using binary search.

######################################################################################################################################################################
Dry run

Let's take x = 10.

We need to find the largest integer whose square is less than or equal to 10.

| Iteration | left | right | mid | mid² | Action        |
| --------- | ---- | ----- | --- | ---- | ------------- |
| 1         | 0    | 10    | 5   | 25   | Too large     |
| 2         | 0    | 4     | 2   | 4    | Valid, save 2 |
| 3         | 3    | 4     | 3   | 9    | Valid, save 3 |
| 4         | 4    | 4     | 4   | 16   | Too large     |

Loop terminates because left = 4 and right = 3.

Answer = 3

Because:
    3^2 <= 10 < 4^2

######################################################################################################################################################################
Complexity analysis

Let x be the input.
- Time Complexity: O(log x) — Binary search halves the search space in every iteration.
- Space Complexity: O(1) — We only use a fixed number of variables.

######################################################################################################################################################################
Edge cases

| Input      | Output | Explanation      |
| ---------- | ------ | ---------------- |
| 0          | 0      | Square root of 0 |
| 1          | 1      | Exact square     |
| 2          | 1      | Floor of √2      |
| 4          | 2      | Exact square     |
| 8          | 2      | Floor of √8      |
| 10         | 3      | Floor of √10     |
| 16         | 4      | Exact square     |
| 2147395600 | 46340  | Large input      |

######################################################################################################################################################################
Important observations

1. We use result to remember the most recent valid answer (mid * mid <= x).
2. When mid * mid < x, we search the right half because a larger valid integer might exist.
3. When mid * mid > x, we search the left half.
4. We don't need math.sqrt(), pow(), or the exponent operator.

Alternative: We can also solve this using Newton's Method, which has better convergence in practice, but binary search is simpler and perfectly efficient for this problem.

######################################################################################################################################################################
Newton's Method (Newton-Raphson Method)
######################################################################################################################################################################

Newton's Method is an iterative numerical technique used to find the roots of equations.
For LeetCode 69, we want to find:    √x

Instead of searching through possible answers using binary search, Newton's Method starts with an initial guess and repeatedly improves it until it gets sufficiently close to the actual square root.

######################################################################################################################################################################
1. Mathematical derivation

We want to find the root of:                y = √x
Rearrange:                                  y^2 - x = 0

Define a function:                          f(y) = y^2 - x

Newton's Method uses this general formula:
    y{n+1} = y{n} - (f(y{n}) / f'(y{n}))

Here:
- y{n} = current guess
- y{n+1}  = improved guess
- f'(y{n}) = derivative of the function

Since:
    f(y) = y^2 - x

Its derivative is:
    f'(y) = 2y

Substitute into Newton's formula:
     y{n+1} = y{n} - ( (y^2 - x) // 2y)

Simplifying:

 y{n+1} = 1 / 2 ( y{n} + (x / y{n}) )

This is the formula we use to calculate the square root. and moving this formula to code

######################################################################################################################################################################
2. Python implementation

class Solution:
    def mySqrt(self, x: int) -> int:
        if x == 0:
            return 0

        guess = x
        while guess * guess > x:
            guess = (guess + x // guess) // 2

        return guess

Notice that we use integer division (//) because we need the floor of the square root.

######################################################################################################################################################################
3. Dry run: x = 10

Initially:
    guess = 10

We repeatedly apply:
    guess = (guess + x // guess) // 2

| Iteration | Previous guess | New guess (integer) |
| --------- | -------------- | ------------------- |
| 1         | 10             | 5                   |
| 2         | 5              | 3                   |
| 3         | 3              | 3                   |

Let's understand the calculations:

Iteration 1:
    guess = (10 + 10//10) // 2 = 5.5
    Integer result = 5.

Iteration 2:
    guess = (5 + 10//5) // 2 = 3.5
    Integer result = 3.

Iteration 3:
    guess = (3 + 10//3) // 2 = approx 3.166 ]
    Integer result = 3.

Now:
    3^2 = 9 <= 10

The loop terminates.
Answer = 3.

######################################################################################################################################################################
4. Why does Newton's Method converge so quickly?

The key idea is that every iteration brings us significantly closer to the actual square root.

Imagine we want to find √100.

######################################################################################################################################################################
Convergence example: √100

Starting guess = 100

Initial 100

Iteration 1
    50.5

Iteration 2
    26.24

Iteration 3
    15.02

Iteration 4
    10.84

Iteration 5
    10.03

Iteration 6
    10

Values rounded for illustration. Actual integer-division implementation reaches 10 in fewer iterations.
The method has quadratic convergence near the root. Roughly speaking, the number of correct digits can double with each iteration.

######################################################################################################################################################################
5. Complexity comparison

| Approach        | Time complexity | Space |
| --------------- | --------------- | ----- |
| Binary Search   | O(log x)        | O(1)  |
| Newton's Method | O(log x)        | O(1)  |

Newton's Method typically converges much faster in terms of iterations, although both are efficient here.

######################################################################################################################################################################
6. When should you use Newton's Method?

Newton's Method is useful for:

- Finding square roots and other roots.
- Solving nonlinear equations.
- Numerical optimization.
- Scientific and engineering calculations.

My recommendation for LeetCode 69: Understand both approaches, but use Binary Search as your primary solution. It is easier to reason about, has predictable behavior, and directly satisfies the problem's integer requirement.
"""

class Solution:
    def mySqrt(self, x: int) -> int:

        left = 0
        right = x
        result = 0

        while left <= right:

            mid = (left + right) // 2
            square = mid * mid

            if square == x:
                return mid
            elif square < x:
                result = mid
                left = mid + 1
            else:
                right = mid - 1

        return result

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        # Basic examples
        (4, 2),
        (8, 2),
        (9, 3),

        # Edge cases
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 1),

        # Perfect squares
        (16, 4),
        (25, 5),
        (100, 10),
        (144, 12),
        (10000, 100),

        # Non-perfect squares
        (10, 3),
        (15, 3),
        (26, 5),
        (99, 9),
        (120, 10),

        # Large numbers
        (1000000, 1000),
        (2147395600, 46340),
        (2147483647, 46340),
    ]

    for x, expected in test_cases:
        result = solution.mySqrt(x)

        status = "PASS" if result == expected else "FAIL"

        print(
            f"x = {x:<12} | "
            f"Output = {result:<8} | "
            f"Expected = {expected:<8} | "
            f"{status}"
        )