'''
Pattern: Dynamic Programming (Unbounded Knapsack)

The key difference between Coin Change I and Coin Change II:
- Coin Change I: Find the minimum number of coins required.
- Coin Change II: Find the number of combinations that make up the target amount.
We need to count combinations, not permutations.

######################################################################################################################################################################
1. Understand the problem

Suppose:
      amount = 5
      coins = [1, 2, 5]

Possible combinations:
      1 + 1 + 1 + 1 + 1
      1 + 1 + 1 + 2
      1 + 2 + 2
      5

Answer = 4

Notice:
      1 + 2 + 2
      2 + 1 + 2
      2 + 2 + 1

These are the same combination, not three different combinations.

######################################################################################################################################################################
2. Brute force: Recursion / DFS

Let's first build a recursive solution.

We have two choices for every coin:
1. Take the current coin.
2. Skip the current coin and move to the next denomination.

Define:
      dfs(i, remaining)

Meaning:
      Number of ways to make remaining amount using coins starting from index i.

For example:
      coins = [1, 2, 5]
      amount = 5

Initial state:
      dfs(0, 5)

At every state, we have two choices.

Choice 1: Take the current coin

      If we take coin coins[i], we reduce the remaining amount but stay at the same index.
      Why stay at the same index?
      Because we have an unlimited supply of each denomination.
            dfs(i, remaining - coins[i])

Choice 2: Skip the current coin

      If we skip the current coin, we move to the next index.
            dfs(i + 1, remaining)

Why can't we go backwards?
      Because we want to avoid counting permutations.
      For example, once we skip denomination 1, we should never be allowed to use it again.

### Base cases
There are three possibilities:
      1. If remaining == 0, we found a valid combination. Return 1.
      2. If remaining < 0, this combination is invalid. Return 0.
      3. If i == len(coins), we have exhausted all denominations without reaching the target. Return 0.

### Recursive implementation
      class Solution:
      def change(self, amount: int, coins: list[int]) -> int:

            def dfs(i, remaining):

                  if remaining == 0:
                  return 1

                  if remaining < 0:
                  return 0

                  if i == len(coins):
                  return 0

                  # Choice 1: Take current coin
                  take = dfs(i, remaining - coins[i])

                  # Choice 2: Skip current coin
                  skip = dfs(i + 1, remaining)

                  return take + skip

            return dfs(0, amount)

Problem
 This solution has exponential time complexity because it repeatedly solves the same states.

######################################################################################################################################################################
3. Identify the repeated work (DP intuition)

Consider:
      amount = 5
      coins = [1, 2, 5]

Our recursion explores two branches:

- Take the current coin.
- Skip the current coin.

Different paths can eventually reach the same state.

For example, these two paths:
      dfs(0, 4)
          |
          TAKE coin 1
          |
      dfs(0, 3)
          |
          TAKE coin 1
          |
      dfs(0, 2)
          |
          SKIP coin 1
          |
      dfs(1, 2)

And:
      dfs(0, 4)
          |
          SKIP coin 1
          |
      dfs(1, 4)
          |
          TAKE coin 2
          |
      dfs(1, 2)

More importantly, once different recursive paths reach an identical (i, remaining) state, the number of possible combinations from that point onward is identical.

Therefore, we only need to calculate each state once.

Our DP state is:
      dp[i][remaining]

Meaning:
Number of ways to make remaining amount using coins starting from index i.

There are:
- n possible coin indices.
- amount + 1 possible remaining amounts.

Total states:      O(n × amount)

Each state has two transitions:
- Take.
- Skip.

So the time complexity becomes:      O(n × amount)

######################################################################################################################################################################
4. Top-down DP (Memoization)

We can directly convert our recursive solution into DP by caching the results.

   class Solution:
       def change(self, amount: int, coins: list[int]) -> int:

           memo = {}
           def dfs(i, remaining):
               if remaining == 0:
                   return 1
               if remaining < 0 or i == len(coins):
                   return 0
               if (i, remaining) in memo:
                   return memo[(i, remaining)]

               take = dfs(i, remaining - coins[i])
               skip = dfs(i + 1, remaining)
               memo[(i, remaining)] = take + skip

               return memo[(i, remaining)]

           return dfs(0, amount)

Complexity:

- Time: O(n × amount)
- Space: O(n × amount) for memoization.
- Recursion stack: O(n + amount) in the worst case.

######################################################################################################################################################################
5. Bottom-up DP (Tabulation)

Now let's derive the iterative solution.

We defined:
      dp[i][remaining]

      Number of ways to make remaining using coins starting from index i.

Our recurrence is:
       dp[i][remaining] = dp[i][remaining-coins[i]] + dp[i+1][remaining]

Where:
- First term = take current coin.
- Second term = skip current coin.

### Base cases
      If the remaining amount is zero, we have exactly one valid combination: choose nothing.

Therefore:
      dp[i][0] = 1

If we have exhausted all coins and the amount is positive:
      dp[n][remaining] = 0

### Implementation

      class Solution:
          def change(self, amount: int, coins: list[int]) -> int:

              n = len(coins)
              dp = [[0] * (amount + 1) for _ in range(n + 1)]

              # Base case: amount 0 can always be formed in 1 way
              for i in range(n + 1):
                  dp[i][0] = 1

              for i in range(n - 1, -1, -1):

                  for remaining in range(1, amount + 1):

                      # Skip current coin
                      skip = dp[i + 1][remaining]

                      # Take current coin
                      take = 0

                      if remaining >= coins[i]:
                          take = dp[i][remaining - coins[i]]

                      dp[i][remaining] = take + skip

              return dp[0][amount]

Complexity:
- Time: O(n × amount)
- Space: O(n × amount)

######################################################################################################################################################################
6. Space optimization (1D DP)

We can optimize the 2D DP into a 1D array.

Recall our recurrence:
       dp[i][remaining] = dp[i][remaining-coins[i]] + dp[i+1][remaining]

We can process one coin at a time and reuse the same array.

The important detail is the iteration direction.
      For every coin, iterate the amount from left to right.

Why?
      Because we want unlimited usage of the current coin.

When calculating:
      dp[remaining] += dp[remaining - coin]

dp[remaining - coin] must already include the current coin's contribution.

dp[remaining] represents:
      The number of combinations that can form the amount remaining, using only the coin denominations processed so far.

### Implementation

      class Solution:
          def change(self, amount: int, coins: list[int]) -> int:

              dp = [0] * (amount + 1)
              dp[0] = 1

              for coin in coins:
                  for remaining in range(coin, amount + 1):
                      dp[remaining] += dp[remaining - coin]
              return dp[amount]

Complexity:

- Time: O(n × amount)
- Space: O(amount)

######################################################################################################################################################################
7. Dry run of 1D DP

Input:
      amount = 5
      coins = [1, 2, 5]

Initial state:
      dp = [1, 0, 0, 0, 0, 0]


dp[x] represents the number of combinations to make amount x using the coins processed so far.

Iteration 1: coin = 1

Initially, only amount 0 is possible.
      dp = [1, 1, 1, 1, 1, 1]

Iteration 2: coin = 2
      dp = [1, 1, 2, 2, 3, 3]

For example:
      dp[4] += dp[4 - 2]
            = 1 + 2
            = 3

The three combinations are:
      1 + 1 + 1 + 1
      1 + 1 + 2
      2 + 2


Iteration 3: coin = 5
      dp = [1, 1, 2, 2, 3, 4]


Final answer:
      dp[5] = 4

Answer = 4

######################################################################################################################################################################
8. Why does loop order matter?

This is one of the most important concepts in Coin Change II.

Correct implementation:

   for coin in coins:
       for remaining in range(coin, amount + 1):
           dp[remaining] += dp[remaining - coin]

This counts combinations.

But consider reversing the loops:

   for remaining in range(1, amount + 1):
       for coin in coins:
           if remaining >= coin:
               dp[remaining] += dp[remaining - coin]

This counts permutations because different coin orders can contribute separately.

For example:
      coins = [1, 2]
      amount = 3

Combinations:
      1 + 1 + 1
      1 + 2

Answer = 2.

Permutations:
      1 + 1 + 1
      1 + 2
      2 + 1

Answer = 3.

The outer loop determines the denomination ordering, ensuring that we never go backwards to previously processed coins.

######################################################################################################################################################################
9. Summary

| Approach              | Time          | Space         |
| --------------------- | ------------- | ------------- |
| Brute force recursion | Exponential   | O(n + amount) |
| Top-down DP           | O(n × amount) | O(n × amount) |
| Bottom-up 2D          | O(n × amount) | O(n × amount) |
| Bottom-up 1D          | O(n × amount) | O(amount)     |

My recommendation: Understand the top-down solution first, especially the (i, remaining) state and the take/skip decisions. Then learn the 1D optimization.

The most important distinction to remember:
- Outer loop = coins, inner loop = amounts → combinations.
- Outer loop = amounts, inner loop = coins → permutations.

This is the fundamental pattern behind many Unbounded Knapsack problems.
'''

class Solution:
    def change(self, amount: int, coins: list[int]) -> int:

        def dfs(i, remaining):

            if remaining == 0:
                return 1

            if remaining < 0:
                return 0

            if i == len(coins):
                return 0

            # Choice 1: Take current coin
            take = dfs(i, remaining - coins[i])

            # Choice 2: Skip current coin
            skip = dfs(i + 1, remaining)

            return take + skip

        return dfs(0, amount)

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        # Examples from LeetCode
        (5, [1, 2, 5], 4),
        (3, [2], 0),
        (10, [10], 1),

        # Edge cases
        (0, [1, 2, 5], 1),       # Amount is zero
        (0, [5], 1),             # Zero amount, single coin
        (1, [2, 5, 10], 0),      # All coins larger than amount
        (5, [1], 1),             # Single denomination
        (10, [1], 1),            # Only one possible denomination

        # Different combinations
        (4, [1, 2, 3], 4),
        (6, [1, 2, 3], 7),
        (7, [2, 3, 5], 2),
        (8, [2, 5], 1),
        (12, [1, 2, 5], 13),

        # Larger denominations
        (100, [1, 5, 10, 25], 242),
        (20, [2, 4, 6], 11),
        (50, [5, 10, 20, 25], 13),

        # Unsorted coins
        (5, [5, 1, 2], 4),
        (10, [10, 1, 5, 2], 11),

        # Larger amount
        (100, [1, 2, 5, 10, 20, 50], 4562),
    ]

    for i, (amount, coins, expected) in enumerate(test_cases, 1):
        result = solution.change(amount, coins)

        status = "PASS" if result == expected else "FAIL"

        print(f"Test Case {i}: {status}")
        print(f"Amount: {amount}, Coins: {coins}")
        print(f"Expected: {expected}, Got: {result}")
        print("-" * 50)