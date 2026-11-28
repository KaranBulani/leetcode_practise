"""
1. Problem understanding

Implement pow(x, n), which calculates (x^n).

You are given:
- x: A floating-point number.
- n: An integer (can be positive, zero, or negative).
Return (x) raised to the power (n).

Examples:
    Input: x = 2.0, n = 10
    Output: 1024.0

    Input: x = 2.1, n = 3
    Output: 9.261

    Input: x = 2.0, n = -2
    Output: 0.25

######################################################################################################################################################################
2. Approach: Binary Exponentiation (Exponentiation by Squaring)

The naive approach is multiplying x by itself n times.

For example:
         2^{10} = 2 × 2 × 2 × ..... × 2

Time complexity: (O(n)).
We can optimize this to O(log n) using Binary Exponentiation.

The key observation is:
x^n =      (x^{n//2})^2               if n is even
       x × (x^{n//2})^2               if n is odd

Instead of multiplying x repeatedly, we square the base and halve the exponent.

######################################################################################################################################################################
Example: Calculate 2^{10}

| Iteration | Base (x) | Exponent (n) | Result |
| --------- | ---------- | -------------- | ------ |
| Initial   | 2          | 10             | 1      |
| 1         | 4          | 5              | 1      |
| 2         | 16         | 2              | 4      |
| 3         | 256        | 1              | 4      |
| 4         | 65536      | 0              | 1024   |

Notice that we only need a few iterations!

######################################################################################################################################################################
4. Dry run

Let's calculate:
    x = 2.0
    n = 10

Initially:
    result = 1

| Step | n  | x     | n % 2 | Operation         | result |
| ---- | -- | ----- | ----- | ----------------- | ------ |
| 1    | 10 | 2     | 0     | Square x, halve n | 1      |
| 2    | 5  | 4     | 1     | result *= x       | 4      |
| 3    | 2  | 16    | 0     | Square x, halve n | 4      |
| 4    | 1  | 256   | 1     | result *= x       | 1024   |
| 5    | 0  | 65536 | -     | Stop              | 1024   |

Final answer:       1024.0

######################################################################################################################################################################

5. Why do we check n % 2 == 1?

This is the most important part of the algorithm.
Consider:
         2^{10} = 2^{2} × 2^{8}

For an even exponent:
         x^{10} = (x^2)^5

For an odd exponent:
         x^5 = x × (x^2)^2

Whenever the exponent is odd, we extract one x and multiply it into result.
Then we square the base and halve the exponent.

This is why we need:
    if n % 2 == 1:
        result *= x

######################################################################################################################################################################
6. Handling negative exponents

Remember:
     x^{-n} = 1 / x^n

For example:
     2^{-3} = 1 / {2}^3 = 1 / 8

That's why we do:

    if n < 0:
        x = 1 / x
        n = -n

After this transformation, we can use exactly the same algorithm for positive and negative exponents.

######################################################################################################################################################################
7. Complexity analysis

Let (n) be the absolute value of the exponent.

| Complexity | Value           | Explanation                                 |
| ---------- | --------------- | ------------------------------------------- |
| Time       |  O(log n)       | Exponent is divided by 2 in every iteration |
| Space      |  O(1)           | Only a few variables are used               |

######################################################################################################################################################################
8. Important edge cases

| Input            | Expected output |
| ---------------- | --------------- |
|  x = 2, n = 10   |  1024           |
|  x = 2, n = -2   |  0.25           |
|  x = 2, n = 0    |  1              |
|  x = 5, n = 1    |  5              |
|  x = 2, n = -3   |  0.125          |
|  x = -2, n = 3   |  -8             |
|  x = -2, n = 4   |  16             |
|  x = 0.5, n = 3  |  0.125          |

######################################################################################################################################################################
9. Key takeaway

The core concept is Binary Exponentiation.

Remember these three operations:

    if n % 2 == 1:
        result *= x

    x *= x
    n //= 2


Instead of processing every multiplication individually, we reduce the exponent by half in every iteration.

This technique is useful beyond this LeetCode problem, especially in modular exponentiation, cryptography, and competitive programming.
"""

class Solution:
    def myPow(self, x: float, n: int) -> float:

        if n < 0:
            x = 1 / x
            n = -n

        result = 1

        while n > 0:

            if n % 2 == 1:
                result *= x

            x *= x
            n //= 2

        return result


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        # Examples from LeetCode
        (2.00000, 10, 1024.00000),
        (2.10000, 3, 9.26100),
        (2.00000, -2, 0.25000),

        # Zero exponent
        (2.00000, 0, 1.00000),
        (-2.00000, 0, 1.00000),
        (0.00000, 1, 0.00000),

        # Positive exponents
        (3.00000, 4, 81.00000),
        (5.00000, 3, 125.00000),
        (10.00000, 2, 100.00000),

        # Negative exponents
        (2.00000, -3, 0.12500),
        (5.00000, -2, 0.04000),
        (10.00000, -1, 0.10000),

        # Negative bases
        (-2.00000, 2, 4.00000),
        (-2.00000, 3, -8.00000),
        (-2.00000, -2, 0.25000),
        (-2.00000, -3, -0.12500),

        # Base between -1 and 1
        (0.50000, 3, 0.12500),
        (0.50000, -2, 4.00000),
        (-0.50000, 3, -0.12500),
        (-0.50000, 2, 0.25000),

        # Base = 1 and -1
        (1.00000, 100, 1.00000),
        (-1.00000, 100, 1.00000),
        (-1.00000, 101, -1.00000),
        (-1.00000, -101, -1.00000),

        # Large exponents
        (2.00000, 31, 2147483648.00000),
        (1.00000, 2147483647, 1.00000),
        (1.00000, -2147483648, 1.00000),
        (-1.00000, -2147483648, 1.00000),

        # Fractional bases
        (1.50000, 2, 2.25000),
        (2.50000, -2, 0.16000),
    ]

    for x, n, expected in test_cases:
        result = solution.myPow(x, n)

        status = "PASS" if abs(result - expected) < 1e-5 else "FAIL"

        print(
            f"{status} | x={x}, n={n} | "
            f"Expected={expected} | Actual={result}"
        )