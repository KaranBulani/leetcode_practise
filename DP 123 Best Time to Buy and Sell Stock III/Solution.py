'''
The key constraint is that you can complete at most 2 transactions.

A transaction consists of:
1. Buying a stock.
2. Selling that stock.
You cannot buy again until you have sold your previous stock.

######################################################################################################################################################################
                                                                              TOP DOWN
######################################################################################################################################################################
1. DP state definition

Let's define:
      dfs(i, can_buy, transactions_left)


Where:
- i: Current day.
- can_buy: Whether we are allowed to buy on the current day.
- transactions_left: Number of transactions (buy + sell) we can still complete.

Initially:
      dfs(0, True, 2)
      We start at day 0, are free to buy, and have 2 transactions available.

######################################################################################################################################################################
2. Take / Skip decisions

We have two possible decisions depending on our current state.

Case 1: We are allowed to buy

We have two choices:
- Take: Buy the stock today.
- Skip: Do nothing and move to the next day.

      buy = -prices[i] + dfs(i + 1, False, transactions_left)
      skip = dfs(i + 1, True, transactions_left)

Why -prices[i]?
Because buying a stock costs money, so it reduces our profit.

Case 2: We are holding a stock (allowed to sell)

We have two choices:
- Take: Sell the stock today.
- Skip: Continue holding it.

      sell = prices[i] + dfs(i + 1, True, transactions_left - 1)
      skip = dfs(i + 1, False, transactions_left)

Why decrement transactions_left when selling?
Because a transaction is complete only when we sell the stock.

######################################################################################################################################################################
3. Base cases

We stop when:
      if i == len(prices):
          return 0

      if transactions_left == 0:
          return 0

Once we have completed 2 transactions, we cannot make any more profit.

######################################################################################################################################################################
4. Complete Top-Down DP solution

      class Solution:
          def maxProfit(self, prices: List[int]) -> int:

              memo = {}
              def dfs(i: int, can_buy: bool, transactions_left: int) -> int:

                  if i == len(prices) or transactions_left == 0:
                      return 0

                  state = (i, can_buy, transactions_left)
                  if state in memo:
                      return memo[state]

                  if can_buy:
                      buy = -prices[i] + dfs(i + 1, False, transactions_left)
                      skip = dfs(i + 1, True, transactions_left)
                      memo[state] = max(buy, skip)
                  else:
                      sell = prices[i] + dfs(i + 1, True, transactions_left - 1)
                      skip = dfs(i + 1, False, transactions_left)
                      memo[state] = max(sell, skip)

                  return memo[state]
              return dfs(0, True, 2)


######################################################################################################################################################################
5. Where is the repeated work?

Without memoization, we explore both take and skip decisions at every day.

Recursion tree (without memoization)

                         dfs(0, B, 2)
                        /            \
                  BUY /                \ SKIP
                     /                  \
             dfs(1, S, 2)             dfs(1, B, 2)
              /       \                /       \
          SELL       SKIP           BUY       SKIP
           /           \              /          \
    dfs(2,B,1)     dfs(2,S,2)   dfs(2,S,2)    dfs(2,B,2)
       /   \          /   \        /   \         /   \
     ...   ...      ...   ...    ...   ...     ...   ...

Look carefully at these two branches:

                         dfs(0, B, 2)
                        /            \
                       /              \
              dfs(1, S, 2)          dfs(1, B, 2)
                    |                     |
                  SKIP                  BUY
                    |                     |
                    v                     v
              dfs(2, S, 2)          dfs(2, S, 2)

Both branches reach exactly the same state: dfs(2, False, 2)
Even though we reached it through different decisions, the remaining problem is identical.
This creates an exponential recursion tree.


However, consider this state:
      dfs(3, True, 1)

Regardless of how we arrived at this state, the remaining problem is identical:
- We are on day 3.
- We are allowed to buy.
- We have one transaction remaining.

We don't care about the decisions that led us here. Only the current state matters.

Therefore, we cache the result using:
      memo[(i, can_buy, transactions_left)]


Number of possible states:
- i: N possible days.
- can_buy: 2 possibilities.
- transactions_left: 3 possibilities (0, 1, 2).

Total states:      N × 2 × 3 = 6N

Each state performs constant work.
| Complexity      | Result                     |
| --------------- | -------------------------- |
| Time            | O(N)                 |
| Space           | O(N) for memoization |
| Recursion stack | O(N)                 |

######################################################################################################################################################################
6. Dry run

Consider:
      prices = [3, 3, 5, 0, 0, 3, 1, 4]


One optimal strategy:

Transaction 1                                                                             Profit = 2
Buy at day 1                                                                              ₹3
Sell at day 2                                                                             ₹5

Transaction 2                                                                             Profit = 4
Buy at day 4                                                                              ₹0
Sell at day 7                                                                             ₹4

Maximum profit                                                                            6

######################################################################################################################################################################
7. Important DP intuition

Notice something interesting: we don't need to track our actual buying price.

Why?

Because when we buy, we subtract the stock price from our profit:
 -profit = -prices[i]

When we sell, we add the stock price:
 profit = prices[i]

So the entire transaction is naturally represented through accumulated profit.


######################################################################################################################################################################
                                                                        Bottom-Up DP
######################################################################################################################################################################
1. DP state definition

We defined:
      dfs(i, can_buy, transactions_left)

Our bottom-up equivalent:
      dp[i][can_buy][transactions_left]


Meaning:
Maximum profit we can achieve starting from day i, given whether we can buy and how many transactions we have left.

We want:
      dp[0][1][2]

Here, 1 means we can buy, and 2 means we have two transactions remaining.



3D DP ARRAY:

dp[day][can_buy][transactions_left]

AXIS REPRESENTATION:

                  Z-AXIS
             transactions_left
                  0  1  2
                  |
                  |
                  |
                  +---------- Y-AXIS
                 /             can_buy
                /                0, 1
               /
              /
             X-AXIS
              day
             0 ... n


DIMENSIONS:

X = n + 1       (day)
Y = 2           (can_buy)
Z = 3           (transactions_left)

Total elements = (n + 1) * 2 * 3


######################################################################################################################################################################
2. Base cases

From our recursive solution:
      if i == n or transactions_left == 0:
          return 0

Therefore:
      dp[n][can_buy][transactions_left] = 0
      dp[i][can_buy][0] = 0


We initialize everything to zero.

######################################################################################################################################################################
3. Transition equations

These are exactly the same decisions as our recursive solution.

When can_buy = 1:

We can either buy or skip.
 dp[i][1][t] = max( -prices[i] + dp[i+1][0][t], dp[i+1][1][t] )

When can_buy = 0: (cannot buy)

We can either sell or skip.
 dp[i][0][t] = max( prices[i] + dp[i+1][1][t-1], dp[i+1][0][t] )

Notice that both transitions depend on the next day (i + 1).
Therefore, we iterate backwards from the last day.

######################################################################################################################################################################
4. Bottom-Up implementation

      class Solution:
          def maxProfit(self, prices: List[int]) -> int:

              n = len(prices)
              # dp[day][can_buy][transactions_left]
              dp = [
                  [[0] * 3 for _ in range(2)]
                  for _ in range(n + 1)
              ]

              for i in range(n - 1, -1, -1):
                  for transactions_left in range(1, 3):

                      # We are allowed to buy
                      buy = -prices[i] + dp[i + 1][0][transactions_left]
                      skip = dp[i + 1][1][transactions_left]
                      dp[i][1][transactions_left] = max(buy, skip)

                      # We are holding a stock, so we can sell
                      sell = prices[i] + dp[i + 1][1][transactions_left - 1]
                      skip = dp[i + 1][0][transactions_left]
                      dp[i][0][transactions_left] = max(sell, skip)

              return dp[0][1][2]

######################################################################################################################################################################
5. Why do we iterate backwards?

Our recursive transition:
      dfs(i, ...)

depends on:
      dfs(i + 1, ...)

So when filling the DP table, the next day's results must already be calculated.

That's why we use:
      for i in range(n - 1, -1, -1):


######################################################################################################################################################################
6. Complexity

| Metric | Complexity                          |
| ------ | ----------------------------------- |
| Time   | O(N × 2 × 2) = O(N) |
| Space  | O(N × 2 × 3) = O(N) |

######################################################################################################################################################################
7. Space optimization (O(1))

Here is something interesting.

Our current day depends only on the next day:
      dp[i] depends on dp[i + 1]

We don't need to store the entire DP table. We only need the next day's states.

      class Solution:
          def maxProfit(self, prices: List[int]) -> int:

              # next_dp[can_buy][transactions_left]
              next_dp = [[0] * 3 for _ in range(2)]

              for price in reversed(prices):

                  curr_dp = [[0] * 3 for _ in range(2)]

                  for t in range(1, 3):

                      # Can buy
                      buy = -price + next_dp[0][t]
                      skip = next_dp[1][t]

                      curr_dp[1][t] = max(buy, skip)

                      # Holding stock: can sell
                      sell = price + next_dp[1][t - 1]
                      skip = next_dp[0][t]

                      curr_dp[0][t] = max(sell, skip)

                  next_dp = curr_dp

              return next_dp[1][2]


In the space-optimized solution:
next_dp[can_buy][transactions_left] represents the maximum profit we can achieve from the next day onwards, given whether we are allowed to buy and how many transactions we have remaining.

Similarly:
curr_dp[can_buy][transactions_left] represents the maximum profit we can achieve from the current day onwards, given whether we are allowed to buy and how many transactions we have remaining.

O(1) space
Time complexity: O(N).
Space complexity: O(1), because we maintain only two 2 × 3 DP arrays.

######################################################################################################################################################################
Important takeaway

Notice how smoothly we converted our Top-Down solution:

1. Recursive state → DP table state.
2. Recursive base cases → DP initialization.
3. Recursive calls → DP table lookups.
4. Recursive execution order → Reverse iteration.
5. Memoization → Tabulation.

The transition equations never changed. Only the way we evaluate the states changed.

This is the most important skill when converting Top-Down DP into Bottom-Up DP.
'''
from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        n = len(prices)
        # dp[day][can_buy][transactions_left]
        dp = [
            [[0] * 3 for _ in range(2)]
            for _ in range(n + 1)
        ]

        for i in range(n - 1, -1, -1):
            for transactions_left in range(1, 3):
                # We are allowed to buy
                buy = -prices[i] + dp[i + 1][0][transactions_left]
                skip = dp[i + 1][1][transactions_left]
                dp[i][1][transactions_left] = max(buy, skip)

                # We are holding a stock, so we can sell
                sell = prices[i] + dp[i + 1][1][transactions_left - 1]
                skip = dp[i + 1][0][transactions_left]
                dp[i][0][transactions_left] = max(sell, skip)

        return dp[0][1][2]

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        # Official examples
        ([3, 3, 5, 0, 0, 3, 1, 4], 6),
        ([1, 2, 3, 4, 5], 4),
        ([7, 6, 4, 3, 1], 0),

        # Edge cases
        ([1], 0),
        ([1, 5], 4),
        ([5, 1], 0),
        ([2, 2, 2, 2, 2], 0),
        ([1, 2, 1, 2, 1, 2], 2),
        ([1, 5, 2, 8], 10),
        ([3, 2, 6, 5, 0, 3], 7),
        ([1, 10, 2, 3, 4, 5], 13),
        ([10, 1, 10, 1, 10], 18),
        ([1, 3, 2, 8, 4, 9], 12),

        # Larger price fluctuations
        ([100000, 0, 100000, 0, 100000], 200000),
        ([0, 100000], 100000),
        ([100000, 0], 0),
    ]

    for i, (prices, expected) in enumerate(test_cases, 1):
        result = solution.maxProfit(prices)

        status = "PASS" if result == expected else "FAIL"

        print(f"Test Case {i}: {status}")
        print(f"Input:    {prices}")
        print(f"Expected: {expected}")
        print(f"Actual:   {result}")
        print("-" * 50)