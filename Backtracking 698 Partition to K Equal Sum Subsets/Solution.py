'''
Pattern: Backtracking + Bitmasking / Dynamic Programming
The problem asks us to divide an array into k non-empty subsets such that every subset has the same sum.

######################################################################################################################################################################
1. Understand the problem

Example:
nums = [4, 3, 2, 3, 5, 2, 1]
k = 4

Total sum:
    total = 20
    target = total // k = 5

We need to create 4 subsets, each having sum 5.

    One valid partition:
    [5]
    [4, 1]
    [3, 2]
    [3, 2]

Therefore, return True.

######################################################################################################################################################################
2. Important observations

Before starting backtracking, apply these optimizations:
1. If total % k != 0, return False.
2. Every subset must have sum target = total // k.
3. If the largest element is greater than target, return False.
4. Every element must be used exactly once.

######################################################################################################################################################################
3. Backtracking approach

The most intuitive approach is to fill one bucket at a time.

We maintain:
- curr_sum: Current bucket's sum.
- start: Index from which we can select elements.
- k: Number of buckets remaining.
- used: Tracks elements already included.

Once curr_sum == target, we start filling the next bucket.

### Python solution

class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        total = sum(nums)
        if total % k != 0:
            return False

        target = total // k
        nums.sort(reverse=True)
        if nums[0] > target:
            return False

        used = [False] * len(nums)
        def backtrack(start, curr_sum, remaining):
            if remaining == 1:
                return True

            if curr_sum == target:
                return backtrack(0, 0, remaining - 1)

            for i in range(start, len(nums)):
                if used[i]:
                    continue
                if curr_sum + nums[i] > target:
                    continue

                used[i] = True
                if backtrack(i + 1, curr_sum + nums[i], remaining):
                    return True
                used[i] = False

            return False
        return backtrack(0, 0, k)

######################################################################################################################################################################
4. Dry run

Input:
    nums = [4, 3, 2, 3, 5, 2, 1]
    k = 4

After sorting descending:
    nums = [5, 4, 3, 3, 2, 2, 1]
    target = 5

The recursion tries to fill buckets:

Bucket 1
5   Sum = 5
Bucket completed.

Bucket 2
4   1   = 5
Bucket completed.

Bucket 3
3   2   = 5
Bucket completed.

Bucket 4
3   2   = 5
All 4 buckets completed.

Notice this important condition:

if remaining == 1:
    return True

Why don't we build the last bucket?
Because if the first k-1 buckets have been filled correctly, all remaining unused elements must sum to the target.

######################################################################################################################################################################
5. Complexity analysis

Let n be the length of nums.
| Complexity | Value                         |
| ---------- | ----------------------------- |
| Time       | O(k × 2ⁿ) approximately       |
| Space      | O(n) recursion and used array |

Backtracking has exponential worst-case complexity.

######################################################################################################################################################################
6. Alternative: Bitmask + Memoization (interesting for DP)

There is another way to approach this problem.

Instead of maintaining a used array, represent used elements using a bitmask.

For example, with:
nums = [4, 3, 2]

A bitmask:
mask = 101

means:
- Index 0 is used.
- Index 1 is unused.
- Index 2 is used.

We can represent the complete state using:
mask

The current bucket sum can actually be calculated from the mask:
currSum = (Σ nums[i] for used i) mod target

This is a useful DP observation.

######################################################################################################################################################################
Bitmask DP solution

class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        total = sum(nums)
        if total % k != 0:
            return False

        target = total // k
        nums.sort(reverse=True)
        if nums[0] > target:
            return False

        n = len(nums)
        full_mask = (1 << n) - 1
        memo = {}
        def dfs(mask):
            if mask == full_mask:
                return True

            if mask in memo:
                return memo[mask]

            curr_sum = 0
            for i in range(n):
                if mask & (1 << i):
                    curr_sum += nums[i]

            curr_sum %= target
            for i in range(n):
                # Skip if used
                if mask & (1 << i):
                    continue
                # skip if over target
                if curr_sum + nums[i] > target:
                    continue

                # add it in used
                new_mask = mask | (1 << i)
                if dfs(new_mask):
                    memo[mask] = True
                    return True

            memo[mask] = False
            return False

        return dfs(0)


Why does this work?
Whenever the current bucket reaches target, the modulo operation resets its sum to zero.

For example:

target = 5
curr_sum = 5
curr_sum % target = 0

So we don't need to explicitly track which bucket we're currently filling.

The bitmask already tells us which elements have been consumed.

### Complexity

- Time: O(n × 2^n)
- Space: O(2^n)

This is a more DP-oriented solution.

######################################################################################################################################################################
7. What I recommend learning from this problem

There are three important concepts here:
1. Backtracking: Build one subset at a time and undo choices when they fail.
2. Pruning: Sort descending and skip elements that exceed the target.
3. Bitmask DP: Represent a collection of selected elements using an integer.

Since you're practising recursion and DP, I'd particularly focus on understanding why the bitmask alone is sufficient to represent the state.

The key question to ask yourself is:
If I know exactly which elements have been used, do I really need to remember the current bucket number and current bucket sum?

In this problem, the answer is no. The used-element mask determines the current bucket sum modulo the target.
'''
class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        pass

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        # Examples from LeetCode
        ([4, 3, 2, 3, 5, 2, 1], 4, True),
        ([1, 2, 3, 4], 3, False),

        # Basic cases
        ([1, 1], 2, True),
        ([1, 2], 1, True),
        ([2, 2, 2, 2], 2, True),
        ([2, 2, 2, 2], 4, True),

        # Equal elements
        ([5, 5, 5, 5, 5, 5], 3, True),
        ([5, 5, 5, 5, 5], 2, False),
        ([1, 1, 1, 1, 1, 1, 1, 1], 4, True),

        # Different subset combinations
        ([1, 2, 3, 4, 5, 6], 3, True),
        ([1, 2, 3, 4, 5, 6], 4, False),
        ([2, 1, 4, 5, 6], 3, True),
        ([10, 10, 10, 7, 7, 7, 7, 7, 7], 3, True),

        # Impossible partitions
        ([1, 2, 3, 5], 2, False),
        ([1, 1, 1, 2, 2, 2], 3, True),
        ([1, 2, 3, 4, 5], 2, False),
        ([10, 1, 1, 1, 1, 1, 1], 3, False),

        # k = 1 and k = nums.length
        ([3, 7, 2, 8], 1, True),
        ([3, 3, 3, 3], 4, True),
        ([1, 2, 3, 4], 4, False),

        # Larger values
        ([10000, 10000, 10000, 10000], 4, True),
        ([10000, 9999, 9998, 9997], 2, False),

        # More complex combinations
        ([4, 4, 4, 6, 6, 6], 3, True),
        ([2, 2, 2, 2, 3, 4, 5], 4, False),
        ([8, 8, 8, 8, 4, 4, 4, 4], 4, True),

        # Minimum and maximum constraints
        ([1], 1, True),
        ([1] * 16, 16, True),
        ([1] * 16, 5, False),
    ]

    for i, (nums, k, expected) in enumerate(test_cases, 1):
        result = solution.canPartitionKSubsets(nums, k)

        status = "PASS" if result == expected else "FAIL"

        print(f"Test Case {i}: {status}")
        print(f"Input:    nums={nums}, k={k}")
        print(f"Expected: {expected}")
        print(f"Actual:   {result}")
        print("-" * 60)