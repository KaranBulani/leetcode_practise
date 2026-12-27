'''
Problem: Given an array prices and an integer k, find the maximum profit you can achieve using at most k transactions.

A transaction consists of:
1. Buying one stock.
2. Selling that stock.
You must sell before buying again.

This is a generalization of:
- LeetCode 121: At most 1 transaction.
- LeetCode 122: Unlimited transactions.
- LeetCode 123: At most 2 transactions.
- LeetCode 188: At most k transactions.

Let's solve it using the same Take / Skip + DP methodology.

######################################################################################################################################################################
1. DP state definition

Let's define:
 dfs(i, canBuy, transactionsLeft)

Meaning:
The maximum profit we can achieve starting from day i, given:
- canBuy = True: We are allowed to buy.
- canBuy = False: We currently hold a stock and can sell.
- transactionsLeft: Number of transactions (sells) remaining.

Important: We decrement transactionsLeft when we SELL, not when we BUY.
Why? Because a transaction is completed only after selling.

######################################################################################################################################################################
2. Take / Skip decisions

We have two possible states.

Case 1: We can buy
      We have two choices:
      - Skip: Don't buy today.
      - Take: Buy today, spending prices[i].
      dfs(i, True, t) = max(dfs(i + 1, True, t), -prices[i] + dfs(i + 1, False, t))

Case 2: We are holding a stock
      We have two choices:
      - Skip: Continue holding the stock.
      - Take: Sell today and complete one transaction.
      dfs(i, False, t) = max(dfs(i + 1, False, t), prices[i] + dfs(i + 1, True, t - 1))

######################################################################################################################################################################
3. Base cases

We stop when:
1. We reach the end of the prices array.
2. We have no transactions remaining.
 dfs(i, canBuy, 0) = 0
 dfs(n, canBuy, t) = 0

######################################################################################################################################################################
4. Top-down DP (Memoization)

class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        n = len(prices)
        memo = {}

        def dfs(i: int, can_buy: bool, transactions_left: int) -> int:
            if i == n or transactions_left == 0:
                return 0

            state = (i, can_buy, transactions_left)
            if state in memo:
                return memo[state]

            if can_buy:
                # Skip buying
                skip = dfs(i + 1, True, transactions_left)
                # Buy today
                take = -prices[i] + dfs(i + 1, False, transactions_left)
            else:
                # Skip selling
                skip = dfs(i + 1, False, transactions_left)
                # Sell today
                take = prices[i] + dfs(i + 1, True, transactions_left - 1)

            memo[state] = max(take, skip)
            return memo[state]

        return dfs(0, True, k)

Complexity analysis

There are three dimensions in our state:
- i: At most n values.
- can_buy: 2 values.
- transactions_left: At most k+1 values.

Therefore:
| Complexity | Value               |
| ---------- | ------------------- |
| Time       |      O(n × k)       |
| Space      |      O(n × k)       |
The space includes the memoization dictionary and recursion stack.

######################################################################################################################################################################
5. Bottom-up DP with space optimization

We can optimize the space to O(k).

Remember that our recurrence only depends on the next day:
 dfs(i,...)     →     dfs(i+1,...)
Therefore, we don't need to store results for every day.

We only need:
- next_buy[t]: Maximum profit from the next day when we are free to buy.
- next_hold[t]: Maximum profit from the next day when we are holding a stock.

We process prices backwards.

For each day and each remaining transaction count:
 curBuy[t] = max(nextBuy[t], -price + nextHold[t])
 curHold[t] = max(nextHold[t], price + nextBuy[t-1])

Once we finish processing the current day, it becomes the next day for the next iteration.

Implementation:

class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        n = len(prices)
        if n < 2 or k == 0:
            return 0

        # Unlimited transactions optimization
        if k >= n // 2:
            return sum(
                max(0, prices[i] - prices[i - 1])
                for i in range(1, n)
            )

        next_buy = [0] * (k + 1)
        next_hold = [0] * (k + 1)

        for i in range(n - 1, -1, -1):

            cur_buy = [0] * (k + 1)
            cur_hold = [0] * (k + 1)

            for t in range(1, k + 1):

                # Free to buy
                skip = next_buy[t]
                take = -prices[i] + next_hold[t]

                cur_buy[t] = max(skip, take)

                # Holding stock
                skip = next_hold[t]
                take = prices[i] + next_buy[t - 1]

                cur_hold[t] = max(skip, take)

            next_buy = cur_buy
            next_hold = cur_hold

        return next_buy[k]

Complexity:

| Metric | Complexity          |
| ------ | ------------------- |
| Time   |       O(n × k)      |
| Space  |       O(k)          |

######################################################################################################################################################################
6. Why do we have the unlimited transactions optimization?

Consider:

if k >= n // 2:
    return sum(
        max(0, prices[i] - prices[i - 1])
        for i in range(1, n)
    )

The maximum possible number of completed transactions is:
 n // 2

This is because each transaction requires at least two days: one to buy and another to sell.
If k is greater than or equal to this limit, we effectively have unlimited transactions.
In that case, we can simply accumulate every positive price difference.

For example:

prices = [1, 3, 2, 5, 4, 8]

Profit:
 (3-1) + (5-2) + (8-4) = 9

We don't need the more expensive DP solution.

######################################################################################################################################################################
7. Comparing Stock DP problems

| Problem | Transactions    | DP state             |
| ------- | --------------- | -------------------- |
| 121     | 1               | dfs(i, can_buy)    |
| 122     | Unlimited       | dfs(i, can_buy)    |
| 123     | 2               | dfs(i, can_buy, 2) |
| 188     | K               | dfs(i, can_buy, k) |
| 714     | Unlimited + fee | dfs(i, can_buy)    |

The important takeaway:

Stock problems are largely variations of the same DP framework.
The three questions to ask are:
1. Can I buy or sell today?
2. What is the profit associated with taking that action?
3. Does taking that action consume a transaction?

Once you identify these three things, most stock DP problems become straightforward variations of Take / Skip.
My recommendation: Understand the top-down solution thoroughly first. The space-optimized version is simply an optimization of the same recurrence, not a different algorithm.
'''

class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        n = len(prices)
        memo = {}

        def dfs(i: int, can_buy: bool, transactions_left: int) -> int:
            if i == n or transactions_left == 0:
                return 0

            state = (i, can_buy, transactions_left)
            if state in memo:
                return memo[state]

            if can_buy:
                # Skip buying
                skip = dfs(i + 1, True, transactions_left)
                # Buy today
                take = -prices[i] + dfs(i + 1, False, transactions_left)
            else:
                # Skip selling
                skip = dfs(i + 1, False, transactions_left)
                # Sell today
                take = prices[i] + dfs(i + 1, True, transactions_left - 1)

            memo[state] = max(take, skip)
            return memo[state]

        return dfs(0, True, k)

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        # LeetCode examples
        (2, [2, 4, 1], 2),
        (2, [3, 2, 6, 5, 0, 3], 7),

        # Edge cases
        (1, [1], 0),                         # Single day
        (1, [1, 2, 3, 4, 5], 4),            # Continuously increasing
        (1, [5, 4, 3, 2, 1], 0),            # Continuously decreasing
        (2, [5, 4, 3, 2, 1], 0),            # No profitable transaction
        (2, [1, 2, 3, 4, 5], 4),            # Multiple rises, k = 2
        (1, [3, 2, 6, 5, 0, 3], 4),         # Only one transaction allowed
        (2, [3, 2, 6, 5, 0, 3], 7),         # Two transactions
        (3, [1, 2, 3, 4, 5, 6], 5),         # k greater than necessary
        (3, [7, 6, 4, 3, 1], 0),            # Strictly decreasing
        (2, [2, 2, 2, 2, 2], 0),            # All prices equal
        (2, [1, 5, 2, 8], 10),              # Two profitable transactions
        (2, [1, 5, 1, 5, 1, 5], 8),         # Repeated buy/sell opportunities
        (2, [5, 1, 5, 1, 5], 8),            # Alternating prices
        (1, [1000, 0, 1000], 1000),        # Maximum price range
        (2, [0, 1000, 0, 1000], 2000),     # Maximum possible profit
        (100, [1, 3, 2, 8, 4, 9], 13),     # Large k
    ]

    for i, (k, prices, expected) in enumerate(test_cases, 1):
        result = solution.maxProfit(k, prices)

        status = "PASS" if result == expected else "FAIL"

        print(
            f"Test {i}: {status} | "
            f"k={k}, prices={prices} | "
            f"Expected={expected}, Got={result}"
        )